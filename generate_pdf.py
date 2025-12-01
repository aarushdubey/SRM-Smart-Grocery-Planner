from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'SRM Smart Grocery Planner - Project Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, 'Page ' + str(self.page_no()), 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 6, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 5, body)
        self.ln()

pdf = PDF()
pdf.add_page()

# 1. Introduction
pdf.chapter_title('1. Introduction')
pdf.chapter_body(
    "The SRM Smart Grocery Planner is a web-based application designed to help students and families optimize their grocery spending. "
    "When shopping with a fixed budget, it is often difficult to decide which items to prioritize to get the most value for money. "
    "This application solves that problem automatically."
)

# 2. Problem Statement
pdf.chapter_title('2. Problem Statement')
pdf.chapter_body(
    "- Constraint: You have a fixed amount of money (Budget).\n"
    "- Input: A list of grocery items, each with a Price and a Priority Value (how important the item is to you, from 1-10).\n"
    "- Goal: Select a subset of items such that the total cost does not exceed the budget, and the total priority value is maximized."
)

# 3. Algorithm Used
pdf.chapter_title('3. Algorithm Used: 0/1 Knapsack Problem')
pdf.chapter_body(
    "To solve this optimization problem, we use the 0/1 Knapsack Algorithm, a classic Dynamic Programming approach.\n\n"
    "How it Works (Simply Explained):\n"
    "Imagine you have a knapsack (bag) that can only carry a certain weight. You have several items, each with a weight and a value. "
    "You want to pack the bag with the most valuable items without breaking it.\n"
    "- In our project:\n"
    "    - Knapsack Capacity = Total Budget (INR)\n"
    "    - Item Weight = Item Price (INR)\n"
    "    - Item Value = Priority Score (1-10)\n\n"
    "The algorithm builds a table to calculate the maximum value possible for every budget amount up to your total limit, ensuring we make the mathematically best choice.\n\n"
    "Complexity:\n"
    "- Time Complexity: O(N * W), where N is the number of items and W is the budget.\n"
    "- Space Complexity: O(N * W) for the DP table."
)

# 4. Project Workflow
pdf.chapter_title('4. Project Workflow')
pdf.chapter_body(
    "The application follows a client-server architecture:\n\n"
    "1. User Interface (Frontend): The user enters their budget and adds grocery items (Name, Price, Priority) via a web page.\n"
    "2. API Request: When 'Optimize' is clicked, the data is sent as JSON to the backend.\n"
    "3. Processing (Backend): The C++ server receives the data.\n"
    "4. Algorithm Execution: The 0/1 Knapsack function runs to find the optimal selection.\n"
    "5. Result: The server returns the selected items and total cost.\n"
    "6. Display: The web page updates to show the optimized list."
)

# 5. Technology Stack
pdf.chapter_title('5. Technology Stack')
pdf.chapter_body(
    "- Language: C++ (for core logic and performance)\n"
    "- Web Framework: Crow (C++ Microframework)\n"
    "- Frontend: HTML, CSS, JavaScript\n"
    "- Build Tool: CMake\n"
    "- Deployment: Docker"
)

# 6. Workflow Diagram
pdf.chapter_title('6. Workflow Diagram')
pdf.set_font('Courier', '', 9)
pdf.multi_cell(0, 4, 
"""
[User Inputs Budget & Items]
          |
    (Click Optimize)
          |
          v
[Frontend: JavaScript]
          |
 (POST /api/optimize JSON)
          |
          v
[C++ Backend Server]
          |
     (Parse Data)
          |
          v
[Knapsack Algorithm Solver]
          |
  (Calculate Optimal Set)
          |
          v
[Generate Result JSON]
          |
   (Return Response)
          |
          v
[Frontend: Display Selected Items]
""")

pdf.output("SRM_Grocery_Planner_Report.pdf")
print("PDF generated successfully.")
