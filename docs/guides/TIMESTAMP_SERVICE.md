# Timestamp Service Documentation

This document provides a comprehensive overview of the timestamp service, its API, and its integration into the KawKawTrack application.

## 1. Overview

The timestamp service provides a reliable and consistent source of time for the entire application. It is designed to solve the problem of timestamp inaccuracies caused by relying on client-side clocks.

Key features:
- **Centralized Time Source**: A single source of truth for timestamps.
- **UTC Standard**: All timestamps are in UTC to avoid timezone-related issues.
- **Millisecond Precision**: Timestamps are provided with millisecond precision.
- **API Accessibility**: The service is accessible via a simple REST API.
- **LangChain Integration**: The service is integrated into the AI agent via a LangChain tool.

## 2. API Endpoint

The timestamp service exposes a single GET endpoint:

- **URL**: `/api/timestamp`
- **Method**: `GET`
- **Success Response**:
  - **Code**: 200
  - **Content**: `{"timestamp":"YYYY-MM-DDTHH:MM:SS.ssssss+00:00"}`
- **Error Response**:
  - **Code**: 500
  - **Content**: `{"detail":"Internal Server Error"}`

## 3. LangChain Tool

The timestamp service is integrated into the AI agent via a LangChain tool named `get_current_timestamp`.

- **Tool Name**: `get_current_timestamp`
- **Description**: "Gets the current server time in UTC."
- **Usage**:

  The tool can be invoked by the LangChain agent when it needs to access the current time. The agent has been prompted to use this tool when asked for the current time.

## 4. Maintenance and Troubleshooting

- **Service Location**: `backend/services/core/timestamp_service.py`
- **Router Location**: `backend/routers/timestamp.py`
- **Tool Location**: `backend/services/ai_ml/tools/timestamp_tool.py`
- **Tests**: `backend/tests/test_timestamp.py`

If the timestamp service is not behaving as expected, check the following:
1.  Ensure the backend server is running.
2.  Check the logs for any errors related to the timestamp service.
3.  Run the tests in `backend/tests/test_timestamp.py` to verify the functionality of the service, API, and tool.
