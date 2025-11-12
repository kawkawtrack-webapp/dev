#!/bin/bash

# KKT Web Application - Cloud Run Deployment Testing Script
# This script tests the deployed Cloud Run service for functionality and performance

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default values
SERVICE_URL=""
TEST_TIMEOUT=30
PERFORMANCE_TESTS=true
VERBOSE=false
REPORT_FILE="cloudrun_test_report_$(date +%Y%m%d_%H%M%S).txt"

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to log output to report file
log_to_report() {
    echo "$1" >> "$REPORT_FILE"
}

# Function to show usage
show_usage() {
    cat << EOF
Usage: $0 [OPTIONS] SERVICE_URL

Test the deployed Cloud Run service for KKT Web Application.

ARGUMENTS:
    SERVICE_URL    The URL of the deployed Cloud Run service

OPTIONS:
    -t, --timeout SECONDS    Timeout for HTTP requests (default: 30)
    -p, --no-performance     Skip performance tests
    -v, --verbose           Enable verbose output
    -r, --report FILE       Custom report file path
    -h, --help              Show this help message

EXAMPLES:
    $0 https://kkt-web-app-abcdef1234-uc.a.run.app
    $0 -t 60 -v https://kkt-web-app-abcdef1234-uc.a.run.app
    $0 --no-performance -r custom_report.txt https://kkt-web-app-abcdef1234-uc.a.run.app

EOF
}

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -t|--timeout)
            TEST_TIMEOUT="$2"
            shift 2
            ;;
        -p|--no-performance)
            PERFORMANCE_TESTS=false
            shift
            ;;
        -v|--verbose)
            VERBOSE=true
            shift
            ;;
        -r|--report)
            REPORT_FILE="$2"
            shift 2
            ;;
        -h|--help)
            show_usage
            exit 0
            ;;
        -*)
            print_error "Unknown option: $1"
            show_usage
            exit 1
            ;;
        *)
            if [[ -z "$SERVICE_URL" ]]; then
                SERVICE_URL="$1"
            else
                print_error "Multiple service URLs provided"
                show_usage
                exit 1
            fi
            shift
            ;;
    esac
done

# Validate required arguments
if [[ -z "$SERVICE_URL" ]]; then
    print_error "Service URL is required"
    show_usage
    exit 1
fi

# Initialize report file
echo "KKT Web Application - Cloud Run Deployment Test Report" > "$REPORT_FILE"
echo "Generated: $(date)" >> "$REPORT_FILE"
echo "Service URL: $SERVICE_URL" >> "$REPORT_FILE"
echo "========================================" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

# Test counters
TOTAL_TESTS=0
PASSED_TESTS=0
FAILED_TESTS=0

# Function to run a test
run_test() {
    local test_name="$1"
    local test_command="$2"
    local expected_status="${3:-0}"
    
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
    
    print_status "Running test: $test_name"
    log_to_report "Test: $test_name"
    
    if [[ "$VERBOSE" == true ]]; then
        print_status "Command: $test_command"
    fi
    
    if eval "$test_command" >> "$REPORT_FILE" 2>&1; then
        print_success "✓ $test_name"
        log_to_report "Result: PASSED"
        PASSED_TESTS=$((PASSED_TESTS + 1))
        return 0
    else
        print_error "✗ $test_name"
        log_to_report "Result: FAILED"
        FAILED_TESTS=$((FAILED_TESTS + 1))
        return 1
    fi
}

# Function to test HTTP endpoint
test_http_endpoint() {
    local endpoint="$1"
    local expected_status="${2:-200}"
    local description="$3"
    
    local test_name="HTTP ${description:-$endpoint}"
    local command="curl -f -s -o /dev/null -w '%{http_code}' --max-time $TEST_TIMEOUT '$SERVICE_URL$endpoint' | grep -q '^$expected_status$'"
    
    run_test "$test_name" "$command"
}

# Function to test API endpoint with JSON response
test_api_endpoint() {
    local endpoint="$1"
    local description="$2"
    
    local test_name="API $description"
    local command="curl -f -s --max-time $TEST_TIMEOUT '$SERVICE_URL$endpoint' | python3 -m json.tool > /dev/null 2>&1"
    
    run_test "$test_name" "$command"
}

# Function to test performance
test_performance() {
    local endpoint="$1"
    local description="$2"
    local max_response_time="${3:-2000}"  # Default 2 seconds
    
    local test_name="Performance $description"
    local command="response_time=\$(curl -o /dev/null -s -w '%{time_total}' --max-time $TEST_TIMEOUT '$SERVICE_URL$endpoint'); if (( \$(echo \"\$response_time > $max_response_time\" | bc -l) )); then exit 1; fi"
    
    run_test "$test_name" "$command"
}

# Start testing
print_status "Starting Cloud Run deployment tests for: $SERVICE_URL"
print_status "Report will be saved to: $REPORT_FILE"
echo ""

# Test 1: Basic connectivity
print_status "=== Basic Connectivity Tests ==="
test_http_endpoint "" 200 "Main Page"
test_http_endpoint "/health" 200 "Health Check"

# Test 2: Static assets
print_status ""
print_status "=== Static Assets Tests ==="
test_http_endpoint "/static/css/main.css" 200 "CSS File"
test_http_endpoint "/static/js/main.js" 200 "JavaScript File"

# Test 3: API Endpoints
print_status ""
print_status "=== API Endpoints Tests ==="
test_api_endpoint "/api/auth/status" "Auth Status"
test_api_endpoint "/api/nutrition/foods" "Nutrition Foods"
test_api_endpoint "/api/emotion/detect" "Emotion Detection"

# Test 4: Database Operations
print_status ""
print_status "=== Database Operations Tests ==="
run_test "Database Connection" "curl -f -s --max-time $TEST_TIMEOUT '$SERVICE_URL/api/health/db' | grep -q '\"database\": \"connected\"'"

# Test 5: Authentication Flow
print_status ""
print_status "=== Authentication Tests ==="
run_test "Login Endpoint" "curl -f -s -X POST --max-time $TEST_TIMEOUT -H 'Content-Type: application/json' -d '{\"email\":\"test@example.com\",\"password\":\"test123\"}' '$SERVICE_URL/api/auth/login' | python3 -m json.tool > /dev/null 2>&1"

# Test 6: Performance Tests (if enabled)
if [[ "$PERFORMANCE_TESTS" == true ]]; then
    print_status ""
    print_status "=== Performance Tests ==="
    test_performance "/" "Main Page Load Time" 2000
    test_performance "/health" "Health Check Response Time" 1000
    test_performance "/api/auth/status" "API Response Time" 1500
fi

# Test 7: Error Handling
print_status ""
print_status "=== Error Handling Tests ==="
run_test "404 Error Handling" "curl -f -s --max-time $TEST_TIMEOUT '$SERVICE_URL/nonexistent-page' | grep -q '404\|Not Found'"
run_test "Invalid API Endpoint" "curl -f -s --max-time $TEST_TIMEOUT '$SERVICE_URL/api/invalid' | grep -q 'error\|404'"

# Test 8: Security Headers
print_status ""
print_status "=== Security Tests ==="
run_test "Security Headers" "curl -f -s -I --max-time $TEST_TIMEOUT '$SERVICE_URL' | grep -i 'x-content-type-options\|x-frame-options\|x-xss-protection'"

# Generate summary
print_status ""
print_status "=== Test Summary ==="
echo "Total Tests: $TOTAL_TESTS" | tee -a "$REPORT_FILE"
echo "Passed: $PASSED_TESTS" | tee -a "$REPORT_FILE"
echo "Failed: $FAILED_TESTS" | tee -a "$REPORT_FILE"

# Calculate success rate
if [[ $TOTAL_TESTS -gt 0 ]]; then
    SUCCESS_RATE=$((PASSED_TESTS * 100 / TOTAL_TESTS))
    echo "Success Rate: ${SUCCESS_RATE}%" | tee -a "$REPORT_FILE"
else
    SUCCESS_RATE=0
    echo "Success Rate: 0%" | tee -a "$REPORT_FILE"
fi

echo "" >> "$REPORT_FILE"
echo "=== Detailed Logs ===" >> "$REPORT_FILE"

# Determine exit code
if [[ $FAILED_TESTS -eq 0 ]]; then
    print_success "All tests passed! ✓"
    echo "" >> "$REPORT_FILE"
    echo "OVERALL RESULT: PASSED" >> "$REPORT_FILE"
    exit 0
else
    print_error "Some tests failed! ✗"
    echo "" >> "$REPORT_FILE"
    echo "OVERALL RESULT: FAILED" >> "$REPORT_FILE"
    exit 1
fi