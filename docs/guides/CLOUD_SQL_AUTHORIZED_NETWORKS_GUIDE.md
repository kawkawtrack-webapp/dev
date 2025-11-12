# Google Cloud SQL: Authorized Networks Visual Guide

## Overview
This guide provides step-by-step visual instructions to help you locate and configure the "Authorized Networks" section in Google Cloud Console for your kktweb-app Cloud SQL instance. You'll learn how to add your IP address (140.82.192.222/32) to allow secure access to your database.

---

## Step 1: Access Google Cloud Console

### 1.1 Navigate to Google Cloud Console
1. Open your web browser
2. Go to [https://console.cloud.google.com](https://console.cloud.google.com)
3. Sign in with your Google account that has access to the kktweb-app project

**Visual Description:**
- You'll see the Google Cloud Console homepage with a search bar at the top
- The page shows your recent projects and resources
- Look for the project selector in the top navigation bar (usually shows your current project name)

### 1.2 Select the Correct Project
1. Click the project selector dropdown at the top of the page (next to the Google Cloud logo)
2. From the list, select **"kktweb-app"** project
3. If you don't see it, use the search box within the dropdown to find it

**Visual Description:**
- The project dropdown shows a list of your Google Cloud projects
- Each project shows the project name, project ID, and a colored circle indicator
- The selected project will be highlighted

---

## Step 2: Navigate to Cloud SQL Instances

### Method A: Using Navigation Menu (Recommended)

#### 2.1 Open the Navigation Menu
1. Look for the **hamburger menu** (☰) icon in the top-left corner of the page
2. Click on it to expand the navigation menu

**Visual Description:**
- The hamburger menu is three horizontal lines stacked vertically
- It's located to the left of the Google Cloud logo
- When clicked, it expands to show a comprehensive menu of all Google Cloud services

#### 2.2 Navigate to Cloud SQL
1. In the expanded menu, scroll down to the **"Database"** section
2. Click on **"SQL"** (it has a database icon next to it)
3. Alternatively, you can find it under **"Storage"** → **"SQL"** in some console versions

**Visual Description:**
- The Database section is typically in the middle of the navigation menu
- Look for the SQL option with a cylindrical database icon
- The menu items are organized in categories with clear visual separation

### Method B: Using Search Bar (Alternative)

#### 2.1 Use the Search Bar
1. Click the search bar at the top of the page (labeled "Search products and resources")
2. Type **"Cloud SQL"** or **"SQL"**
3. Select **"Cloud SQL"** from the dropdown suggestions

**Visual Description:**
- The search bar is prominently displayed at the top center of the page
- As you type, suggestions appear below the search bar
- Cloud SQL will appear with its distinctive database icon

---

## Step 3: Locate Your Cloud SQL Instance

### 3.1 View Cloud SQL Instances Page
1. After navigating to Cloud SQL, you'll see the **"Instances"** tab by default
2. This page lists all your Cloud SQL instances in the current project

**Visual Description:**
- The page has a table layout with columns for Instance name, Database version, Region, and Status
- Each instance is displayed as a row with action buttons on the right
- The top of the page shows tabs like "Instances", "Backups", "Users", etc.

### 3.2 Find Your kktweb-app Instance
1. Look through the list for your instance named **"kktweb-app"**
2. Check the status column to ensure it's **"Running"** (green indicator)
3. If you have many instances, use the filter bar at the top to search by name

**Visual Description:**
- Each instance row shows the instance name prominently on the left
- The status indicator is a colored circle (green for running, red for stopped)
- Action buttons on the right include "Connect", "Edit", "Delete", etc.

---

## Step 4: Access Instance Configuration

### 4.1 Open Instance Details
1. Click on the **instance name** "kktweb-app" (not the action buttons)
2. This will take you to the instance overview page

**Visual Description:**
- The instance name is a clickable link in the first column of the table
- Clicking it navigates away from the instances list to a detailed view
- The overview page shows instance information, metrics, and configuration tabs

### 4.2 Navigate to Configuration Tab
1. On the instance overview page, look for the **"Configuration"** tab
2. Click on **"Configuration"** to access instance settings

**Visual Description:**
- The tabs are located below the instance name and status
- Available tabs typically include "Overview", "Configuration", "Backups", "Users", "Databases", etc.
- The Configuration tab is usually the second or third tab from the left

---

## Step 5: Locate Authorized Networks Section

### 5.1 Find the Connections Section
1. In the Configuration tab, scroll down to find the **"Connections"** section
2. This section controls network access to your Cloud SQL instance

**Visual Description:**
- The Configuration page is divided into collapsible sections
- Each section has a title and a small arrow icon to expand/collapse
- "Connections" is typically located in the middle of the configuration options

### 5.2 Expand Connections Section (if collapsed)
1. If the Connections section is collapsed, click the **expand arrow** (▶) next to it
2. The section will expand to show connection settings

**Visual Description:**
- Collapsed sections show a right-pointing arrow (▶)
- Expanded sections show a down-pointing arrow (▼)
- The arrow is clickable and toggles the section visibility

### 5.3 Locate Authorized Networks
1. Within the Connections section, look for **"Authorized Networks"**
2. This subsection controls which IP addresses can connect to your instance

**Visual Description:**
- Authorized Networks is typically a subsection within Connections
- It has a table format with columns for "Name", "Network", and "Action"
- Below the table, there's usually an "Add network" button

---

## Step 6: Add Your IP Address to Authorized Networks

### 6.1 Click Add Network Button
1. Look for the **"Add network"** button below the Authorized Networks table
2. Click on it to open the add network dialog

**Visual Description:**
- The "Add network" button is typically blue or primary-colored
- It's located directly below the authorized networks table
- The button may have a plus (+) icon next to the text

### 6.2 Fill in Network Details
1. **Name field**: Enter a descriptive name like "Development IP" or "Office IP"
2. **Network field**: Enter your IP address: **140.82.192.222/32**
   - The /32 indicates it's a single IP address
3. **Description field** (optional): Add a note like "IP for development environment"

**Visual Description:**
- The dialog has form fields with labels
- The Name field is typically a text input box
- The Network field requires IP/CIDR format
- There may be validation indicators as you type

### 6.3 Save the Configuration
1. Click the **"Save"** or **"Done"** button in the dialog
2. Wait for the confirmation message that the network was added
3. The new entry should appear in the Authorized Networks table

**Visual Description:**
- Save buttons are typically at the bottom of the dialog
- They may be blue or green, indicating a primary action
- After saving, the dialog closes and you return to the configuration page

---

## Step 7: Verify and Test Connection

### 7.1 Verify the Addition
1. Check that your new entry appears in the Authorized Networks table
2. Verify the IP address is correct: **140.82.192.222/32**
3. Ensure the status shows as active (usually no error indicators)

**Visual Description:**
- The table should now show your new entry
- Each row shows the name, network IP, and action buttons (edit/delete)
- Successful additions don't show error messages or red indicators

### 7.2 Test Connection (Optional)
1. Use your application or database client to test the connection
2. The connection should now work from your IP address
3. If it fails, double-check the IP address and network configuration

---

## Common Pitfalls and Troubleshooting

### Common Issues:

#### 1. Wrong Project Selected
**Problem**: You're in the wrong Google Cloud project
**Solution**: Always verify the project name in the top navigation bar shows "kktweb-app"

#### 2. Instance Not Found
**Problem**: Can't find your Cloud SQL instance
**Solution**: 
- Ensure you're in the correct project
- Check if the instance exists in a different region
- Verify the instance name exactly matches "kktweb-app"

#### 3. Configuration Tab Missing
**Problem**: Can't find the Configuration tab
**Solution**: 
- Make sure you've clicked on the instance name (not action buttons)
- Try refreshing the page
- Check if you have the necessary permissions

#### 4. Authorized Networks Section Not Visible
**Problem**: Can't find the Authorized Networks section
**Solution**: 
- Scroll down through all Configuration sections
- Click expand arrows (▶) on collapsed sections
- Look for "Public IP" setting - it must be enabled for Authorized Networks to work

#### 5. IP Address Format Issues
**Problem**: IP address not accepted
**Solution**: 
- Use CIDR notation: 140.82.192.222/32 (not just 140.82.192.222)
- Ensure no extra spaces or characters
- Verify the IP address is correct

#### 6. Permission Errors
**Problem**: Can't save changes
**Solution**: 
- Ensure you have the "Cloud SQL Admin" role
- Contact your project administrator if needed
- Check if the instance is locked or being modified by someone else

### Alternative Navigation Paths:

#### Path 1: Direct URL
1. Go directly to: `https://console.cloud.google.com/sql/instances/kktweb-app/overview`
2. Replace `kktweb-app` with your actual instance name if different
3. This takes you directly to the instance overview

#### Path 2: Using Resource Manager
1. Go to **Navigation menu** → **IAM & Admin** → **Resource Manager**
2. Select your project
3. Use the search bar to find "Cloud SQL"

#### Path 3: Using Recent Resources
1. Click the search bar at the top
2. Look under "Recent resources" for your Cloud SQL instance
3. Click on it to go directly to the instance

---

## Quick Reference Summary

### Navigation Path:
1. **Google Cloud Console** → **Project: kktweb-app**
2. **Navigation menu** (☰) → **Database** → **SQL**
3. **Instances** → Click **"kktweb-app"** instance name
4. **Configuration** tab → **Connections** section → **Authorized Networks**
5. **Add network** → Enter IP: **140.82.192.222/32** → **Save**

### Key Visual Indicators:
- **Hamburger menu** (☰) for navigation
- **Database icon** for SQL section
- **Green status** for running instances
- **Configuration tab** for settings
- **Expand arrows** (▶/▼) for sections
- **Add network button** for adding IPs

### Required Information:
- **Project**: kktweb-app
- **Instance**: kktweb-app
- **IP Address**: 140.82.192.222/32
- **Required Role**: Cloud SQL Admin (or equivalent)

---

## Security Considerations

1. **Use Specific IPs**: Always use specific IP addresses with /32 notation rather than IP ranges
2. **Regular Cleanup**: Remove authorized networks that are no longer needed
3. **Monitor Access**: Regularly review who has access to your database
4. **Consider Private IP**: For production environments, consider using Private IP instead of Public IP

---

## Need Additional Help?

If you encounter issues:
1. Check the Google Cloud SQL documentation
2. Verify your IAM permissions
3. Contact your Google Cloud administrator
4. Use the Google Cloud Console help feature (question mark icon in the top-right)

This guide should help you successfully add your IP address to the Authorized Networks section of your Cloud SQL instance. The process typically takes 2-3 minutes once you're familiar with the interface.