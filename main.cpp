
#include "crow_all.h"
#include <vector>
#include <string>
#include <algorithm>
#include <iostream>

// Data Structure for Grocery Item
struct Item {
    std::string name;
    std::string category;
    int price;
    int value; // Priority Score (1-10)
};

// Function to solve 0/1 Knapsack Problem
crow::json::wvalue solveGroceryKnapsack(int budget, const std::vector<Item>& items) {
    int n = items.size();
    std::vector<std::vector<int>> dp(n + 1, std::vector<int>(budget + 1, 0));

    // Build DP Table
    for (int i = 1; i <= n; ++i) {
        for (int w = 0; w <= budget; ++w) {
            if (items[i - 1].price <= w) {
                dp[i][w] = std::max(dp[i - 1][w], 
                                  items[i - 1].value + dp[i - 1][w - items[i - 1].price]);
            } else {
                dp[i][w] = dp[i - 1][w];
            }
        }
    }

    // Backtracking to find selected items
    std::vector<crow::json::wvalue> selected_items_json;
    int total_cost = 0;
    int total_value = dp[n][budget];
    int w = budget;

    for (int i = n; i > 0 && total_value > 0; i--) {
        // If value comes from the top (dp[i-1][w]), item was not included
        if (total_value == dp[i - 1][w]) {
            continue;
        } else {
            // Item was included
            const Item& item = items[i - 1];
            crow::json::wvalue item_json;
            item_json["name"] = item.name;
            item_json["category"] = item.category;
            item_json["price"] = item.price;
            item_json["value"] = item.value;
            selected_items_json.push_back(std::move(item_json));

            total_cost += item.price;
            total_value -= item.value;
            w -= item.price;
        }
    }

    crow::json::wvalue result;
    result["selected_items"] = std::move(selected_items_json);
    result["total_cost"] = total_cost;
    result["total_value"] = dp[n][budget];
    result["remaining_budget"] = budget - total_cost;

    return result;
}

int main() {
    crow::SimpleApp app;

    // Route to serve the frontend (index.html)
    CROW_ROUTE(app, "/")
    ([](const crow::request&, crow::response& res) {
        res.set_static_file_info("templates/index.html");
        res.end();
    });

    // API Route to optimize budget
    CROW_ROUTE(app, "/api/optimize").methods(crow::HTTPMethod::POST)
    ([](const crow::request& req) {
        auto x = crow::json::load(req.body);
        if (!x) return crow::response(400);

        int budget = x["budget"].i();
        std::vector<Item> items;

        for (const auto& item_json : x["items"]) {
            items.push_back({
                item_json["name"].s(),
                item_json["category"].s(),
                (int)item_json["price"].i(),
                (int)item_json["value"].i()
            });
        }

        crow::json::wvalue result = solveGroceryKnapsack(budget, items);
        return crow::response(result);
    });

    // Configure to serve static files (CSS/JS)
    // Note: In a real deployment, Nginx usually handles this, but Crow can do it for simple apps.
    // We need to manually handle static files if not using a specific middleware or if set_static_file_info is used differently.
    // However, for this simple setup, we can just read the files.
    // A better way in Crow for static files:
    
    CROW_ROUTE(app, "/static/<string>")
    ([](const crow::request&, crow::response& res, std::string filename){
        res.set_static_file_info("static/" + filename);
        res.end();
    });

    // Run the app on port 8080 or PORT env var
    char* port = std::getenv("PORT");
    uint16_t iPort = static_cast<uint16_t>(port != NULL ? std::stoi(port) : 8080);
    std::cout << "PORT = " << iPort << "\n";
    app.port(iPort).multithreaded().run();
}
