document.addEventListener('DOMContentLoaded', () => {
    const itemsTableBody = document.querySelector('#itemsTable tbody');
    const optimizeBtn = document.getElementById('optimizeBtn');
    const addItemBtn = document.getElementById('addItemBtn');
    
    // State to hold items
    let items = [
        { name: "Rice (5kg)", category: "Essentials", price: 350, value: 10 },
        { name: "Milk (1L)", category: "Dairy", price: 60, value: 9 },
        { name: "Nutella", category: "Snacks", price: 450, value: 4 },
        { name: "Eggs (12)", category: "Dairy", price: 90, value: 8 },
        { name: "Chicken (1kg)", category: "Essentials", price: 280, value: 9 },
        { name: "Chips", category: "Snacks", price: 40, value: 2 },
        { name: "Coke", category: "Beverages", price: 95, value: 3 },
        { name: "Apples (1kg)", category: "Vegetables", price: 180, value: 7 }
    ];

    // Render initial items
    renderItems();

    // Add Item Event
    addItemBtn.addEventListener('click', () => {
        const name = document.getElementById('itemName').value;
        const category = document.getElementById('itemCategory').value;
        const price = parseInt(document.getElementById('itemPrice').value);
        const value = parseInt(document.getElementById('itemValue').value);

        if (name && price && value) {
            items.push({ name, category, price, value });
            renderItems();
            // Clear inputs
            document.getElementById('itemName').value = '';
            document.getElementById('itemPrice').value = '';
            document.getElementById('itemValue').value = '';
        } else {
            alert('Please fill all fields');
        }
    });

    // Optimize Event
    optimizeBtn.addEventListener('click', async () => {
        const budget = parseInt(document.getElementById('budget').value);
        
        if (!budget || budget <= 0) {
            alert('Please enter a valid budget');
            return;
        }

        optimizeBtn.textContent = "Optimizing...";
        optimizeBtn.disabled = true;

        try {
            const response = await fetch('/api/optimize', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    budget: budget,
                    items: items
                })
            });

            if (!response.ok) throw new Error('Optimization failed');

            const result = await response.json();
            displayResults(result);

        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred while optimizing.');
        } finally {
            optimizeBtn.textContent = "Optimize Budget";
            optimizeBtn.disabled = false;
        }
    });

    function renderItems() {
        itemsTableBody.innerHTML = '';
        items.forEach((item, index) => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${item.name}</td>
                <td>${item.category}</td>
                <td>₹${item.price}</td>
                <td>${item.value}</td>
                <td><button class="delete-btn" onclick="removeItem(${index})">×</button></td>
            `;
            itemsTableBody.appendChild(row);
        });
    }

    window.removeItem = (index) => {
        items.splice(index, 1);
        renderItems();
    };

    function displayResults(data) {
        document.getElementById('resultsSection').style.display = 'block';
        
        // Update Summary Cards
        document.getElementById('resTotalCost').textContent = `₹${data.total_cost}`;
        document.getElementById('resTotalValue').textContent = data.total_value;
        document.getElementById('resRemainingBudget').textContent = `₹${data.remaining_budget}`;

        // Update Selected Items List
        const list = document.getElementById('selectedItemsList');
        list.innerHTML = '';
        
        if (data.selected_items && data.selected_items.length > 0) {
            data.selected_items.forEach(item => {
                const li = document.createElement('li');
                li.innerHTML = `
                    <div class="item-info">
                        <strong>${item.name}</strong>
                        <span>${item.category} | Priority: ${item.value}</span>
                    </div>
                    <div class="item-price">₹${item.price}</div>
                `;
                list.appendChild(li);
            });
        } else {
            list.innerHTML = '<li style="text-align:center; color: #666;">No items selected (Budget too low)</li>';
        }

        // Scroll to results
        document.getElementById('resultsSection').scrollIntoView({ behavior: 'smooth' });
    }
});
