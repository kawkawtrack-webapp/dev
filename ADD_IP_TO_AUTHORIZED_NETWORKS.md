# Adding Your IP to Cloud SQL Authorized Networks

This guide will help you add your IP address (140.82.192.222) to the Cloud SQL Authorized Networks to enable database connection.

## Prerequisites
- Access to Google Cloud Console
- Your Cloud SQL instance details:
  - Instance ID: kktweb-app
  - Public IP: 34.72.34.171
  - SSL setting: "Allow only SSL connections"

## Step-by-Step Instructions

### 1. Access Google Cloud Console
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Sign in with your Google account
3. Select your project: `gaia-capstone6-prd`

### 2. Navigate to Cloud SQL Instance
1. In the navigation menu, go to **SQL** → **Instances**
2. Click on your instance: `kktweb-app`

### 3. Add Your IP to Authorized Networks
1. In the instance details page, click on the **Connections** tab
2. Under the **Authorized networks** section, click **Add network**
3. Fill in the following details:
   - **Name**: `Local Development` (or any descriptive name)
   - **Network**: `140.82.192.222/32` (this is your specific IP)
4. Click **Done**
5. Click **Save** at the bottom of the page

### 4. Wait for Changes to Take Effect
- The changes typically take **1-2 minutes** to propagate
- In some cases, it might take up to **5 minutes**

### 5. Test the Connection
After adding your IP, run the quick connection test:
```bash
python quick_connection_test.py
```

## Important Notes

### Security Considerations
- The `/32` suffix ensures only your specific IP address is authorized
- This is more secure than authorizing an entire IP range
- Consider removing this IP when not actively developing

### Troubleshooting
If the connection test fails:
1. Double-check that you saved the changes in Cloud Console
2. Wait a few more minutes for propagation
3. Verify your IP hasn't changed (visit [whatismyip.com](https://whatismyip.com/))
4. Ensure SSL mode is set to "require" in your configuration

### Alternative: Using Cloud SQL Proxy
If you prefer not to authorize your IP address, you can use the Cloud SQL Proxy:
1. Install the Cloud SQL Proxy
2. Update your `.env` file: `CLOUD_SQL_CONNECTION_METHOD=cloud_sql_proxy`
3. Start the proxy before running your application

## Next Steps
Once your IP is authorized and the connection test passes:
1. Start your backend server
2. Verify full application functionality
3. Consider setting up a more permanent solution for production

## Need Help?
If you encounter any issues:
1. Check the Google Cloud SQL documentation
2. Verify your instance is running and accessible
3. Ensure your firewall isn't blocking the connection