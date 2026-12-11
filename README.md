# airFind iCloud

### **Automating Location Requests, Using GitHub Actions and Anisette Server**  

This guide explains how to automate location requests for "Find My Flipper, Open haystack" without requiring a MAC PC. By leveraging GitHub Actions and a scheduled workflow, we can periodically request location data, process it, and upload the results to a secure location such as a web server, cloud storage, or a database.  

---

## **Overview of the Workflow**  

The entire process consists of the following steps:  

1. **Download the necessary files**  
   - Retrieve the required scripts from the "Find My Flipper" repository. These scripts are responsible for making API requests and handling authentication.  

2. **Create a GitHub repository**  
   - This repository will store the workflow, scripts, and any necessary configurations.  

3. **Set up a GitHub Actions workflow**  
   - The workflow is scheduled to run at regular intervals (e.g., every 10 or 30 minutes).  
   - The workflow automatically pulls and deploys an **Anisette Server** container using Docker.  

4. **Make the location request using Python scripts**  
   - The Python scripts from "Find My Flipper" are slightly modified to export the results into a file (e.g., `locat.json`).  
   - Authentication details (tokens, keys) are needed for the request.  
   - These sensitive credentials can securely stored using **GitHub Secrets** to prevent unauthorized access.  

5. **Export and store the location data**  
   - The retrieved location data is processed and saved in `locat.json`.  
   - The file is then uploaded to a destination of choice, such as:  
     - An HTTPS server (via `POST` request)  
     - A cloud storage service (Google Drive, Dropbox, etc.)  
     - A database (SQL-based storage)  
     - A GitHub repository (as an artifact or release file)  

---

## **Detailed Breakdown of the Workflow**  

- **Trigger Mechanism:**  
  - The workflow is executed automatically via a **cron job** that runs every 10 minutes (`*/10 * * * *`).  
  - This ensures that location data is refreshed frequently without manual intervention.  

- **Secrets Management:**  
  - Sensitive data (authentication keys, API tokens) is stored in **GitHub Secrets** instead of being hardcoded in the repository.  
  - This prevents unauthorized access and improves security.  

- **Dockerized Anisette Server:**  
  - The workflow pulls and runs the latest **Anisette v3 Server** Docker image.  
  - This server is required to handle authentication requests for Apple services.  
  - A **custom Docker network** (`mh-network`) is created to allow communication between services.  

- **Python Execution:**  
  - The required dependencies are installed.  
  - The **modified Find My Flipper scripts** are executed to request location data.  
  - The results are stored in `locat.json` for further processing.  

- **Data Upload & Storage:**  
  - The `locat.json` file is uploaded to a specified destination.  
  - The user can choose to:  
    - **Send the file to an HTTPS server** via a `POST` request.  
    - **Upload the file to cloud storage** or a database.  
    - **Store the file in a GitHub repository** as an artifact or release asset.  
  - The stored data can then be decoded and displayed on a website or used for further processing.  

---

## **Execution Time & Performance**  

- The entire workflow takes approximately **30 seconds** to complete.  
- Since it runs every **10 minutes**, the data remains relatively fresh and updated.  

---

## **Customization & Additional Enhancements**  

- **Alternative Storage Methods:**  
  - Instead of an HTTPS server, you can store data in a **SQL database** or upload it as a GitHub artifact.  

- **Enhanced Security Measures:**  
  - You may implement additional encryption when storing or transmitting sensitive data.  

- **Error Handling & Logging:**  
  - Implement error handling mechanisms to detect failed requests or authentication issues.  
  - Logs from the Anisette container are checked to ensure proper deployment.  

---
