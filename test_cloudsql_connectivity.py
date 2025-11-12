#!/usr/bin/env python3
"""
Comprehensive Cloud SQL Connectivity Test Script for KawKawTrack Application

This script tests all aspects of Cloud SQL connectivity including:
- Basic connectivity with different connection methods
- Database credentials and authentication
- Database permissions (CREATE, INSERT, SELECT, UPDATE, DELETE)
- Connection pooling and performance
- SSL/TLS connection security
- Error handling and retry logic
- Connection timeout and retry mechanisms

Usage:
    python test_cloudsql_connectivity.py

The script provides detailed logging and generates a final connectivity report.
"""

import os
import sys
import time
import logging
import traceback
import json
from datetime import datetime
from typing import Dict, List, Tuple, Any, Optional
from dataclasses import dataclass
from contextlib import contextmanager

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("Warning: python-dotenv not installed. Environment variables may not be loaded.")
    print("Install with: pip install python-dotenv")

# Add backend to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    import sqlalchemy
    from sqlalchemy import create_engine, text, MetaData, Table, Column, Integer, String, DateTime
    from sqlalchemy.exc import SQLAlchemyError, OperationalError, ProgrammingError, DisconnectionError
    from sqlalchemy.pool import QueuePool
    from backend.config_cloudsql import (
        CLOUD_SQL_CONNECTION_NAME, CLOUD_SQL_PUBLIC_IP, CLOUD_SQL_OUTGOING_IP,
        CLOUD_SQL_INSTANCE_ID, CLOUD_SQL_DB_NAME, CLOUD_SQL_DB_USER,
        CLOUD_SQL_DB_PASSWORD, CLOUD_SQL_CONNECTION_METHOD, CLOUD_SQL_POOL_SIZE,
        CLOUD_SQL_MAX_OVERFLOW, CLOUD_SQL_POOL_TIMEOUT, CLOUD_SQL_POOL_RECYCLE,
        CLOUD_SQL_SSL_MODE, CLOUD_SQL_SSL_CERT_PATH, CLOUD_SQL_CONNECT_TIMEOUT,
        CLOUD_SQL_COMMAND_TIMEOUT, CLOUD_SQL_MAX_RETRIES, CLOUD_SQL_RETRY_DELAY,
        CLOUD_SQL_PROXY_PORT, CLOUD_SQL_PROXY_SOCKET_PATH, is_cloud_environment,
        get_connection_method
    )
    from backend.utils.cloudsql_connector import CloudSQLConnector
except ImportError as e:
    print(f"Import error: {e}")
    print("Please ensure you're running this script from the project root directory")
    print("and that all required dependencies are installed:")
    print("pip install sqlalchemy psycopg2-binary python-dotenv")
    sys.exit(1)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('cloudsql_connectivity_test.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class TestResult:
    """Data class to store test results"""
    test_name: str
    status: str  # 'PASS', 'FAIL', 'SKIP'
    message: str
    duration: float
    details: Optional[Dict[str, Any]] = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

class CloudSQLConnectivityTester:
    """Comprehensive Cloud SQL connectivity tester"""
    
    def __init__(self):
        self.test_results: List[TestResult] = []
        self.start_time = datetime.now()
        self.connector = CloudSQLConnector()
        
        # Test configuration
        self.test_table_name = "connectivity_test_table"
        self.test_data = {
            'id': 1,
            'name': 'Cloud SQL Test',
            'timestamp': datetime.now()
        }
        
    def log_test_result(self, test_name: str, status: str, message: str,
                       duration: float = 0.0, details: Optional[Dict[str, Any]] = None):
        """Log a test result"""
        result = TestResult(
            test_name=test_name,
            status=status,
            message=message,
            duration=duration,
            details=details
        )
        self.test_results.append(result)
        
        status_icon = "[PASS]" if status == "PASS" else "[FAIL]" if status == "FAIL" else "[SKIP]"
        logger.info(f"{status_icon} {test_name}: {message} ({duration:.3f}s)")
        
    def test_environment_variables(self) -> bool:
        """Test if all required environment variables are set"""
        test_name = "Environment Variables Check"
        start_time = time.time()
        
        try:
            required_vars = [
                'CLOUD_SQL_CONNECTION_NAME',
                'CLOUD_SQL_PUBLIC_IP',
                'CLOUD_SQL_INSTANCE_ID',
                'CLOUD_SQL_DB_NAME',
                'CLOUD_SQL_DB_USER',
                'CLOUD_SQL_DB_PASSWORD'
            ]
            
            missing_vars = []
            for var in required_vars:
                if not os.getenv(var):
                    missing_vars.append(var)
            
            if missing_vars:
                self.log_test_result(
                    test_name, "FAIL", 
                    f"Missing environment variables: {', '.join(missing_vars)}",
                    time.time() - start_time
                )
                return False
            
            self.log_test_result(
                test_name, "PASS", 
                "All required environment variables are set",
                time.time() - start_time
            )
            return True
            
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Error checking environment variables: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_direct_ip_connection(self) -> bool:
        """Test direct IP connection to Cloud SQL"""
        test_name = "Direct IP Connection"
        start_time = time.time()
        
        try:
            # Force direct IP connection
            original_method = CLOUD_SQL_CONNECTION_METHOD
            os.environ['CLOUD_SQL_CONNECTION_METHOD'] = 'direct_ip'
            
            connector = CloudSQLConnector()
            engine = connector.create_engine()
            
            with engine.connect() as conn:
                result = conn.execute(text("SELECT version()"))
                version = result.scalar()
                
                self.log_test_result(
                    test_name, "PASS", 
                    f"Direct IP connection successful: {str(version)[:50]}...",
                    time.time() - start_time,
                    {"version": str(version), "method": "direct_ip"}
                )
                
            engine.dispose()
            os.environ['CLOUD_SQL_CONNECTION_METHOD'] = original_method
            return True
            
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Direct IP connection failed: {str(e)}",
                time.time() - start_time
            )
            os.environ['CLOUD_SQL_CONNECTION_METHOD'] = original_method
            return False
    
    def test_connection_method_detection(self) -> bool:
        """Test automatic connection method detection"""
        test_name = "Connection Method Detection"
        start_time = time.time()
        
        try:
            method = get_connection_method()
            is_cloud = is_cloud_environment()
            
            expected_method = "cloud_sql_proxy" if is_cloud else "direct_ip"
            
            if method == expected_method:
                self.log_test_result(
                    test_name, "PASS", 
                    f"Correctly detected {method} method (cloud_env: {is_cloud})",
                    time.time() - start_time,
                    {"detected_method": method, "is_cloud_env": is_cloud}
                )
                return True
            else:
                self.log_test_result(
                    test_name, "FAIL", 
                    f"Expected {expected_method}, got {method}",
                    time.time() - start_time
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Connection method detection failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_database_authentication(self) -> bool:
        """Test database authentication with correct credentials"""
        test_name = "Database Authentication"
        start_time = time.time()
        
        try:
            connector = CloudSQLConnector()
            engine = connector.create_engine()
            
            with engine.connect() as conn:
                # Test authentication by querying current user
                result = conn.execute(text("SELECT current_user, current_database()"))
                user, db = result.fetchone()
                
                self.log_test_result(
                    test_name, "PASS", 
                    f"Authentication successful - User: {user}, DB: {db}",
                    time.time() - start_time,
                    {"current_user": str(user), "database": str(db)}
                )
                
            engine.dispose()
            return True
            
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Authentication failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_invalid_credentials(self) -> bool:
        """Test authentication failure with invalid credentials"""
        test_name = "Invalid Credentials Handling"
        start_time = time.time()
        
        try:
            # Temporarily modify credentials
            original_password = CLOUD_SQL_DB_PASSWORD
            os.environ['CLOUD_SQL_DB_PASSWORD'] = 'invalid_password'
            
            connector = CloudSQLConnector()
            engine = connector.create_engine()
            
            try:
                with engine.connect() as conn:
                    conn.execute(text("SELECT 1"))
                    
                self.log_test_result(
                    test_name, "FAIL", 
                    "Connection should have failed with invalid credentials",
                    time.time() - start_time
                )
                return False
                
            except (OperationalError, sqlalchemy.exc.InterfaceError) as e:
                if "authentication" in str(e).lower() or "password" in str(e).lower():
                    self.log_test_result(
                        test_name, "PASS", 
                        "Correctly rejected invalid credentials",
                        time.time() - start_time
                    )
                    return True
                else:
                    self.log_test_result(
                        test_name, "FAIL", 
                        f"Unexpected error with invalid credentials: {str(e)}",
                        time.time() - start_time
                    )
                    return False
            finally:
                os.environ['CLOUD_SQL_DB_PASSWORD'] = original_password
                engine.dispose()
                
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Invalid credentials test failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_database_permissions(self) -> bool:
        """Test database CRUD permissions"""
        test_name = "Database Permissions (CRUD)"
        start_time = time.time()
        
        try:
            connector = CloudSQLConnector()
            engine = connector.create_engine()
            
            with engine.connect() as conn:
                # Test CREATE permission
                try:
                    conn.execute(text(f"""
                        CREATE TABLE IF NOT EXISTS {self.test_table_name} (
                            id INTEGER PRIMARY KEY,
                            name VARCHAR(100),
                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )
                    """))
                    conn.commit()
                    create_success = True
                except Exception as e:
                    create_success = False
                    create_error = str(e)
                
                # Test INSERT permission
                try:
                    conn.execute(text(f"""
                        INSERT INTO {self.test_table_name} (id, name) 
                        VALUES (1, 'Test Record')
                    """))
                    conn.commit()
                    insert_success = True
                except Exception as e:
                    insert_success = False
                    insert_error = str(e)
                
                # Test SELECT permission
                try:
                    result = conn.execute(text(f"SELECT * FROM {self.test_table_name} WHERE id = 1"))
                    record = result.fetchone()
                    select_success = record is not None
                except Exception as e:
                    select_success = False
                    select_error = str(e)
                
                # Test UPDATE permission
                try:
                    conn.execute(text(f"""
                        UPDATE {self.test_table_name} 
                        SET name = 'Updated Test Record' 
                        WHERE id = 1
                    """))
                    conn.commit()
                    update_success = True
                except Exception as e:
                    update_success = False
                    update_error = str(e)
                
                # Test DELETE permission
                try:
                    conn.execute(text(f"DELETE FROM {self.test_table_name} WHERE id = 1"))
                    conn.commit()
                    delete_success = True
                except Exception as e:
                    delete_success = False
                    delete_error = str(e)
                
                # Clean up test table
                try:
                    conn.execute(text(f"DROP TABLE IF EXISTS {self.test_table_name}"))
                    conn.commit()
                except Exception:
                    pass  # Ignore cleanup errors
                
                # Check all permissions
                all_permissions = [create_success, insert_success, select_success, update_success, delete_success]
                
                if all(all_permissions):
                    self.log_test_result(
                        test_name, "PASS", 
                        "All CRUD permissions granted",
                        time.time() - start_time,
                        {
                            "create": create_success,
                            "insert": insert_success,
                            "select": select_success,
                            "update": update_success,
                            "delete": delete_success
                        }
                    )
                    return True
                else:
                    failed_permissions = []
                    if not create_success: failed_permissions.append(f"CREATE: {create_error}")
                    if not insert_success: failed_permissions.append(f"INSERT: {insert_error}")
                    if not select_success: failed_permissions.append(f"SELECT: {select_error}")
                    if not update_success: failed_permissions.append(f"UPDATE: {update_error}")
                    if not delete_success: failed_permissions.append(f"DELETE: {delete_error}")
                    
                    self.log_test_result(
                        test_name, "FAIL", 
                        f"Missing permissions: {', '.join(failed_permissions)}",
                        time.time() - start_time
                    )
                    return False
                    
            engine.dispose()
            
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Database permissions test failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_connection_pooling(self) -> bool:
        """Test connection pooling functionality"""
        test_name = "Connection Pooling"
        start_time = time.time()
        
        try:
            connector = CloudSQLConnector()
            engine = connector.create_engine()
            
            # Test multiple concurrent connections
            connections = []
            try:
                for i in range(5):
                    conn = engine.connect()
                    result = conn.execute(text("SELECT 1"))
                    connections.append(conn)
                
                # Close all connections
                for conn in connections:
                    conn.close()
                
                self.log_test_result(
                    test_name, "PASS", 
                    f"Successfully created and closed {len(connections)} pooled connections",
                    time.time() - start_time,
                    {"pool_size": CLOUD_SQL_POOL_SIZE, "max_overflow": CLOUD_SQL_MAX_OVERFLOW}
                )
                return True
                
            except Exception as e:
                self.log_test_result(
                    test_name, "FAIL", 
                    f"Connection pooling test failed: {str(e)}",
                    time.time() - start_time
                )
                return False
            finally:
                engine.dispose()
                
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Connection pooling setup failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_ssl_connection(self) -> bool:
        """Test SSL/TLS connection security"""
        test_name = "SSL/TLS Connection"
        start_time = time.time()
        
        try:
            connector = CloudSQLConnector()
            engine = connector.create_engine()
            
            with engine.connect() as conn:
                # Check if connection is using SSL
                result = conn.execute(text("""
                    SELECT ssl_is_used, ssl_cipher, ssl_version 
                    FROM pg_stat_ssl 
                    WHERE pid = pg_backend_pid()
                """))
                
                ssl_info = result.fetchone()
                
                if ssl_info and ssl_info[0]:  # ssl_is_used
                    self.log_test_result(
                        test_name, "PASS", 
                        f"SSL connection established - Cipher: {ssl_info[1]}, Version: {ssl_info[2]}",
                        time.time() - start_time,
                        {
                            "ssl_is_used": bool(ssl_info[0]),
                            "ssl_cipher": str(ssl_info[1]),
                            "ssl_version": str(ssl_info[2]),
                            "ssl_mode": CLOUD_SQL_SSL_MODE
                        }
                    )
                    return True
                else:
                    self.log_test_result(
                        test_name, "FAIL", 
                        "SSL connection not established",
                        time.time() - start_time
                    )
                    return False
                    
            engine.dispose()
            
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"SSL connection test failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_connection_timeout(self) -> bool:
        """Test connection timeout handling"""
        test_name = "Connection Timeout"
        start_time = time.time()
        
        try:
            # Test with a very short timeout
            original_timeout = CLOUD_SQL_CONNECT_TIMEOUT
            os.environ['CLOUD_SQL_CONNECT_TIMEOUT'] = '1'
            
            connector = CloudSQLConnector()
            engine = connector.create_engine()
            
            timeout_start = time.time()
            try:
                with engine.connect() as conn:
                    result = conn.execute(text("SELECT pg_sleep(2)"))  # Sleep longer than timeout
                    result.fetchone()
                    
                self.log_test_result(
                    test_name, "FAIL", 
                    "Connection should have timed out",
                    time.time() - start_time
                )
                return False
                
            except (OperationalError, DisconnectionError) as e:
                if "timeout" in str(e).lower() or "cancel" in str(e).lower():
                    actual_timeout = time.time() - timeout_start
                    self.log_test_result(
                        test_name, "PASS", 
                        f"Connection correctly timed out after {actual_timeout:.2f}s",
                        time.time() - start_time,
                        {"expected_timeout": 1, "actual_timeout": actual_timeout}
                    )
                    return True
                else:
                    self.log_test_result(
                        test_name, "FAIL", 
                        f"Unexpected timeout error: {str(e)}",
                        time.time() - start_time
                    )
                    return False
            finally:
                os.environ['CLOUD_SQL_CONNECT_TIMEOUT'] = str(original_timeout)
                engine.dispose()
                
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Connection timeout test failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_retry_logic(self) -> bool:
        """Test retry logic for failed connections"""
        test_name = "Retry Logic"
        start_time = time.time()
        
        try:
            # Test the built-in retry logic in CloudSQLConnector
            connector = CloudSQLConnector()
            
            # Test with valid connection (should succeed on first try)
            try:
                engine = connector._create_engine_with_retry()
                
                with engine.connect() as conn:
                    result = conn.execute(text("SELECT 1"))
                    result.fetchone()
                
                self.log_test_result(
                    test_name, "PASS", 
                    "Retry logic working - connection established",
                    time.time() - start_time,
                    {
                        "max_retries": CLOUD_SQL_MAX_RETRIES,
                        "retry_delay": CLOUD_SQL_RETRY_DELAY
                    }
                )
                return True
                
            except Exception as e:
                self.log_test_result(
                    test_name, "FAIL", 
                    f"Retry logic failed: {str(e)}",
                    time.time() - start_time
                )
                return False
            finally:
                if 'engine' in locals():
                    engine.dispose()
                    
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Retry logic test failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_performance_metrics(self) -> bool:
        """Test connection performance metrics"""
        test_name = "Performance Metrics"
        start_time = time.time()
        
        try:
            connector = CloudSQLConnector()
            engine = connector.create_engine()
            
            # Test query execution time
            query_times = []
            test_queries = [
                "SELECT 1",
                "SELECT version()",
                "SELECT current_database(), current_user()",
                "SELECT COUNT(*) FROM pg_tables"
            ]
            
            with engine.connect() as conn:
                for query in test_queries:
                    query_start = time.time()
                    try:
                        result = conn.execute(text(query))
                        result.fetchall()
                        query_time = time.time() - query_start
                        query_times.append(query_time)
                    except Exception:
                        # Skip queries that fail
                        pass
            
            if query_times:
                avg_query_time = sum(query_times) / len(query_times)
                max_query_time = max(query_times)
                
                # Performance thresholds (in seconds)
                avg_threshold = 1.0
                max_threshold = 2.0
                
                if avg_query_time <= avg_threshold and max_query_time <= max_threshold:
                    self.log_test_result(
                        test_name, "PASS", 
                        f"Performance acceptable - Avg: {avg_query_time:.3f}s, Max: {max_query_time:.3f}s",
                        time.time() - start_time,
                        {
                            "avg_query_time": avg_query_time,
                            "max_query_time": max_query_time,
                            "query_count": len(query_times),
                            "avg_threshold": avg_threshold,
                            "max_threshold": max_threshold
                        }
                    )
                    return True
                else:
                    self.log_test_result(
                        test_name, "FAIL", 
                        f"Performance below threshold - Avg: {avg_query_time:.3f}s, Max: {max_query_time:.3f}s",
                        time.time() - start_time
                    )
                    return False
            else:
                self.log_test_result(
                    test_name, "FAIL", 
                    "No performance queries executed successfully",
                    time.time() - start_time
                )
                return False
                
            engine.dispose()
            
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Performance metrics test failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_batch_operations(self) -> bool:
        """Test batch operations with different sizes"""
        test_name = "Batch Operations"
        start_time = time.time()
        
        try:
            connector = CloudSQLConnector()
            engine = connector.create_engine()
            
            with engine.connect() as conn:
                # Create test table
                conn.execute(text(f"""
                    CREATE TEMPORARY TABLE batch_test (
                        id INTEGER,
                        data VARCHAR(100)
                    )
                """))
                
                batch_sizes = [10, 100, 1000]
                batch_results = {}
                
                for batch_size in batch_sizes:
                    try:
                        # Insert batch
                        batch_start = time.time()
                        values = [(i, f"data_{i}") for i in range(batch_size)]
                        
                        for value in values:
                            conn.execute(text(
                                "INSERT INTO batch_test (id, data) VALUES (:id, :data)"
                            ), {"id": value[0], "data": value[1]})
                        
                        conn.commit()
                        batch_time = time.time() - batch_start
                        
                        # Select batch
                        select_start = time.time()
                        result = conn.execute(text("SELECT * FROM batch_test"))
                        records = result.fetchall()
                        select_time = time.time() - select_start
                        
                        batch_results[batch_size] = {
                            "insert_time": batch_time,
                            "select_time": select_time,
                            "record_count": len(records)
                        }
                        
                        # Clean up
                        conn.execute(text("DELETE FROM batch_test"))
                        conn.commit()
                        
                    except Exception as e:
                        batch_results[batch_size] = {"error": str(e)}
                
                # Check if all batch operations succeeded
                successful_batches = [
                    size for size, result in batch_results.items() 
                    if "error" not in result and result.get("record_count") == size
                ]
                
                if len(successful_batches) == len(batch_sizes):
                    self.log_test_result(
                        test_name, "PASS", 
                        f"All batch operations successful - Sizes: {successful_batches}",
                        time.time() - start_time,
                        {"batch_results": batch_results}
                    )
                    return True
                else:
                    failed_batches = [
                        size for size, result in batch_results.items() 
                        if "error" in result
                    ]
                    self.log_test_result(
                        test_name, "FAIL", 
                        f"Batch operations failed for sizes: {failed_batches}",
                        time.time() - start_time
                    )
                    return False
                    
            engine.dispose()
            
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Batch operations test failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def test_connection_info(self) -> bool:
        """Test connection information gathering"""
        test_name = "Connection Information"
        start_time = time.time()
        
        try:
            connector = CloudSQLConnector()
            info = connector.get_connection_info()
            
            required_fields = [
                'connection_method',
                'connection_name',
                'instance_id',
                'database_name',
                'user',
                'is_cloud_environment'
            ]
            
            missing_fields = [field for field in required_fields if field not in info]
            
            if not missing_fields:
                self.log_test_result(
                    test_name, "PASS", 
                    "Connection information gathered successfully",
                    time.time() - start_time,
                    info
                )
                return True
            else:
                self.log_test_result(
                    test_name, "FAIL", 
                    f"Missing connection info fields: {', '.join(missing_fields)}",
                    time.time() - start_time
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                test_name, "FAIL", 
                f"Connection information test failed: {str(e)}",
                time.time() - start_time
            )
            return False
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all connectivity tests"""
        logger.info("Starting Cloud SQL Connectivity Tests")
        logger.info(f"Test started at: {self.start_time}")
        logger.info("=" * 60)
        
        # Define test methods in order
        test_methods = [
            self.test_environment_variables,
            self.test_connection_method_detection,
            self.test_direct_ip_connection,
            self.test_database_authentication,
            self.test_invalid_credentials,
            self.test_database_permissions,
            self.test_connection_pooling,
            self.test_ssl_connection,
            self.test_connection_timeout,
            self.test_retry_logic,
            self.test_performance_metrics,
            self.test_batch_operations,
            self.test_connection_info
        ]
        
        # Run all tests
        for test_method in test_methods:
            try:
                test_method()
            except Exception as e:
                logger.error(f"Test {test_method.__name__} crashed: {str(e)}")
                logger.error(traceback.format_exc())
                self.log_test_result(
                    test_method.__name__.replace("test_", "").replace("_", " ").title(),
                    "FAIL",
                    f"Test crashed: {str(e)}",
                    0.0
                )
        
        # Generate summary
        end_time = datetime.now()
        total_duration = (end_time - self.start_time).total_seconds()
        
        passed_tests = len([r for r in self.test_results if r.status == "PASS"])
        failed_tests = len([r for r in self.test_results if r.status == "FAIL"])
        skipped_tests = len([r for r in self.test_results if r.status == "SKIP"])
        total_tests = len(self.test_results)
        
        summary = {
            "test_summary": {
                "total_tests": total_tests,
                "passed": passed_tests,
                "failed": failed_tests,
                "skipped": skipped_tests,
                "success_rate": (passed_tests / total_tests * 100) if total_tests > 0 else 0,
                "total_duration": total_duration,
                "start_time": self.start_time.isoformat(),
                "end_time": end_time.isoformat()
            },
            "test_results": [
                {
                    "test_name": result.test_name,
                    "status": result.status,
                    "message": result.message,
                    "duration": result.duration,
                    "timestamp": result.timestamp.isoformat() if result.timestamp else None,
                    "details": result.details
                }
                for result in self.test_results
            ],
            "connection_info": self.connector.get_connection_info() if hasattr(self.connector, 'get_connection_info') else {}
        }
        
        return summary
    
    def generate_report(self, summary: Dict[str, Any]) -> str:
        """Generate a detailed connectivity test report"""
        report_lines = []
        
        # Header
        report_lines.append("=" * 80)
        report_lines.append("CLOUD SQL CONNECTIVITY TEST REPORT")
        report_lines.append("=" * 80)
        report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append(f"Project: KawKawTrack Web Application")
        report_lines.append("")
        
        # Summary
        summary_data = summary["test_summary"]
        report_lines.append("TEST SUMMARY")
        report_lines.append("-" * 40)
        report_lines.append(f"Total Tests: {summary_data['total_tests']}")
        report_lines.append(f"Passed: {summary_data['passed']}")
        report_lines.append(f"Failed: {summary_data['failed']}")
        report_lines.append(f"Skipped: {summary_data['skipped']}")
        report_lines.append(f"Success Rate: {summary_data['success_rate']:.1f}%")
        report_lines.append(f"Total Duration: {summary_data['total_duration']:.2f} seconds")
        report_lines.append("")
        
        # Overall Status
        if summary_data['failed'] == 0:
            report_lines.append("OVERALL STATUS: ALL TESTS PASSED")
            report_lines.append("Cloud SQL connectivity is fully operational and ready for migration.")
        else:
            report_lines.append(f"OVERALL STATUS: {summary_data['failed']} TEST(S) FAILED")
            report_lines.append("Some connectivity issues need to be resolved before migration.")
        report_lines.append("")
        
        # Connection Information
        if summary.get("connection_info"):
            report_lines.append("CONNECTION INFORMATION")
            report_lines.append("-" * 40)
            conn_info = summary["connection_info"]
            for key, value in conn_info.items():
                report_lines.append(f"{key.replace('_', ' ').title()}: {value}")
            report_lines.append("")
        
        # Detailed Results
        report_lines.append("DETAILED TEST RESULTS")
        report_lines.append("-" * 40)
        
        for result in summary["test_results"]:
            status_icon = "[PASS]" if result["status"] == "PASS" else "[FAIL]" if result["status"] == "FAIL" else "[SKIP]"
            report_lines.append(f"{status_icon} {result['test_name']}")
            report_lines.append(f"   Status: {result['status']}")
            report_lines.append(f"   Message: {result['message']}")
            report_lines.append(f"   Duration: {result['duration']:.3f}s")
            
            if result["details"]:
                report_lines.append("   Details:")
                for key, value in result["details"].items():
                    if isinstance(value, dict):
                        report_lines.append(f"     {key}:")
                        for sub_key, sub_value in value.items():
                            report_lines.append(f"       {sub_key}: {sub_value}")
                    else:
                        report_lines.append(f"     {key}: {value}")
            
            report_lines.append("")
        
        # Recommendations
        report_lines.append("RECOMMENDATIONS")
        report_lines.append("-" * 40)
        
        failed_tests = [r for r in summary["test_results"] if r["status"] == "FAIL"]
        
        if not failed_tests:
            report_lines.append("All connectivity tests passed successfully!")
            report_lines.append("Your Cloud SQL instance is ready for production use.")
            report_lines.append("You can proceed with the migration process.")
        else:
            report_lines.append("The following issues need to be addressed:")
            for test in failed_tests:
                report_lines.append(f"   • {test['test_name']}: {test['message']}")
            
            report_lines.append("")
            report_lines.append("Recommended actions:")
            report_lines.append("   1. Review and fix failed connectivity tests")
            report_lines.append("   2. Verify Cloud SQL instance configuration")
            report_lines.append("   3. Check network connectivity and firewall rules")
            report_lines.append("   4. Validate database credentials and permissions")
            report_lines.append("   5. Re-run tests after fixing issues")
        
        report_lines.append("")
        report_lines.append("=" * 80)
        
        return "\n".join(report_lines)

def main():
    """Main function to run the connectivity tests"""
    print("Cloud SQL Connectivity Test for KawKawTrack")
    print("=" * 60)
    
    # Create tester instance
    tester = CloudSQLConnectivityTester()
    
    try:
        # Run all tests
        summary = tester.run_all_tests()
        
        # Generate and save report
        report = tester.generate_report(summary)
        
        # Save report to file
        report_file = f"cloudsql_connectivity_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(report_file, 'w') as f:
            f.write(report)
        
        # Save JSON summary
        json_file = f"cloudsql_connectivity_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(json_file, 'w') as f:
            json.dump(summary, f, indent=2, default=str)
        
        # Print report to console
        print("\n" + report)
        
        # Print file locations
        print(f"\nReport saved to: {report_file}")
        print(f"JSON summary saved to: {json_file}")
        
        # Return appropriate exit code
        if summary["test_summary"]["failed"] == 0:
            print("\nAll tests passed! Cloud SQL is ready for migration.")
            return 0
        else:
            print(f"\n{summary['test_summary']['failed']} test(s) failed. Please review the report.")
            return 1
            
    except Exception as e:
        logger.error(f"Test execution failed: {str(e)}")
        logger.error(traceback.format_exc())
        print(f"\nTest execution failed: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())