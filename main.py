import numpy as np

def analyze_store_sales():
    print("=== Store Sales & Inventory Analyzer ===")
    
    sales_data = np.array([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ])

    total_sales = np.sum(sales_data)
    highest_sale = np.max(sales_data)
    lowest_sale = np.min(sales_data)
    
    print(f"\n--- Sales Report ---")
    print(f"Total Sales: {total_sales}")
    print(f"Highest Single Sale: {highest_sale}")
    print(f"Lowest Single Sale: {lowest_sale}")

if __name__ == "__main__":
    analyze_store_sales()