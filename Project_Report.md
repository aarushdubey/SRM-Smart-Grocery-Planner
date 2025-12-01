# SRM Smart Grocery Planner - Project Report

## 1. Introduction
The **SRM Smart Grocery Planner** is a web-based application designed to help students and families optimize their grocery spending. When shopping with a fixed budget, it is often difficult to decide which items to prioritize to get the most value for money. This application solves that problem automatically.

## 2. Problem Statement
- **Constraint**: You have a fixed amount of money (Budget).
- **Input**: A list of grocery items, each with a **Price** and a **Priority Value** (how important the item is to you, from 1-10).
- **Goal**: Select a subset of items such that the total cost does not exceed the budget, and the total priority value is maximized.

## 3. Algorithm Used: 0/1 Knapsack Problem
To solve this optimization problem, we use the **0/1 Knapsack Algorithm**, a classic Dynamic Programming approach.

### How it Works (Simply Explained)
Imagine you have a knapsack (bag) that can only carry a certain weight. You have several items, each with a weight and a value. You want to pack the bag with the most valuable items without breaking it.
- In our project:
    - **Knapsack Capacity** = Total Budget (₹)
    - **Item Weight** = Item Price (₹)
    - **Item Value** = Priority Score (1-10)

The algorithm builds a table to calculate the maximum value possible for every budget amount up to your total limit, ensuring we make the mathematically best choice.

### Complexity
- **Time Complexity**: O(N * W), where N is the number of items and W is the budget.
- **Space Complexity**: O(N * W) for the DP table.

## 4. Project Workflow

The application follows a client-server architecture:

1.  **User Interface (Frontend)**: The user enters their budget and adds grocery items (Name, Price, Priority) via a web page.
2.  **API Request**: When "Optimize" is clicked, the data is sent as JSON to the backend.
3.  **Processing (Backend)**: The C++ server receives the data.
4.  **Algorithm Execution**: The 0/1 Knapsack function runs to find the optimal selection.
5.  **Result**: The server returns the selected items and total cost.
6.  **Display**: The web page updates to show the optimized list.

## 5. Technology Stack
-   **Language**: C++ (for core logic and performance)
-   **Web Framework**: Crow (C++ Microframework)
-   **Frontend**: HTML, CSS, JavaScript
-   **Build Tool**: CMake
-   **Deployment**: Docker

## 6. Workflow Diagram

```mermaid
graph TD
    A[User Inputs Budget & Items] -->|Click Optimize| B(Frontend: JavaScript)
    B -->|POST /api/optimize JSON| C{C++ Backend Server}
    C -->|Parse Data| D[Knapsack Algorithm Solver]
    D -->|Calculate Optimal Set| E[Generate Result JSON]
    E -->|Return Response| B
    B -->|Update UI| F[Display Selected Items]
```

## 7. How to Run Locally

### Prerequisites
- C++ Compiler (g++ or clang++)
- CMake
- Git

### Steps
1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd srm-grocery-planner
    ```

2.  **Build the project**:
    ```bash
    mkdir build
    cd build
    cmake ..
    make
    ```

3.  **Run the application**:
    ```bash
    ./srm_grocery_planner
    ```

4.  **Access the App**:
    Open your browser and go to `http://localhost:8080`

## 8. Deployment (Docker)

To deploy using Docker:

1.  **Build the Docker Image**:
    ```bash
    docker build -t srm-grocery-planner .
    ```

2.  **Run the Container**:
    ```bash
    docker run -p 8080:8080 srm-grocery-planner
    ```

### Deploying to Render.com
1.  Push your code to GitHub/GitLab.
2.  Create a new **Web Service** on Render.
3.  Connect your repository.
4.  Select **Docker** as the Runtime.
5.  Click **Create Web Service**. Render will automatically build and deploy using the `Dockerfile`.

## 9. Future Enhancements
-   **User Accounts**: Save preferences and history.
-   **Nutritional Info**: Optimize for protein/calories alongside budget.
-   **Supermarket Integration**: Fetch real-time prices from APIs.
-   **Multiple Currencies**: Support for USD, EUR, etc.
