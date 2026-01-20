import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

def create_sample_csv():
    """Creates a sample CSV file if it doesn't exist."""
    sample_data = {
        'Date': ['2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05',
                 '2023-01-06', '2023-01-07', '2023-01-08', '2023-01-09', '2023-01-10'],
        'Product': ['Laptop', 'Mouse', 'Laptop', 'Keyboard',
                    'Laptop', 'Mouse', 'Laptop', 'Keyboard'],
        'Quantity Sold': [5, 15, 3, 8, 4, 10, 2, 5],
        'Revenue ($)': [5000, 300, 3000, 800, 4000, 200, 1000, 500]
    }
    df = pd.DataFrame(sample_data)
    df.to_csv('sales_data.csv', index=False)
    print("Sample CSV file created: sales_data.csv")
    return df

def load_and_analyze_data():
    """Load CSV file and perform analysis"""
    try:
        # Load the CSV file
        df = pd.read_csv('sales_data.csv')
        print("✅ CSV file loaded successfully!")
        print("\n📊 Data Preview:")
        print(df.head())
        print(f"\n📈 Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")

        # Ensure date column is in datetime type
        df['Date'] = pd.to_datetime(df['Date'])

        return df
    except FileNotFoundError:
        print("❌ CSV file not found. Creating a sample CSV file.")
        return create_sample_csv()
    
    def calculate_insights(df):
        """Calculate and print insights from the data"""
        #1. Total Revenue
        total_revenue = df['Revenue ($)'].sum()

        # 2. Best-selling product (based on quantity sold)
        product_sales = df.groupby('Product')['Quantity Sold'].sum()
        best_product = product_sales.idxmax()
        best_product_quantity = product_sales.max()

        #3. Day with highest sales(by revenue)
        daily_sales = df.groupby('Date')['Revenue ($)'].sum()
        highest_sales_day = daily_sales.idxmax()
        highest_sales_amount = daily_sales.max()

        #4. Additional insights
        avg_revenue_per_sale = df['Revenue ($)'].mean()
        total_quantity_sold = df['Quantity Sold'].sum()
        unique_products = df['Product'].nunique()

        insights = {
            "Total Revenue": total_revenue,
            'best_product': best_product,
            'best_product_quantity': best_product_quantity,
            'highest_sales_day': highest_sales_day,
            'highest_sales_amount': highest_sales_amount,
            'avg_revenue_per_sale': avg_revenue_per_sale,
            'total_quantity_sold': total_quantity_sold,
            'unique_products': unique_products
        }
    
    return insights

def save_results(insights):
    """Save insights to text file"""
    with open('sales_summary.txt', 'w') as file:
        file.write("=" * 50 + "\n")
        file.write("SALES DATA ANALYSIS REPORT\n")
        file.write("=" * 50 + "\n\n")
        
        file.write(f"Total Revenue: ${insights['total_revenue']:,.2f}\n")
        file.write(f"Best-Selling Product: {insights['best_product']} "
                  f"({insights['best_product_quantity']} units sold)\n")
        file.write(f"Highest Sales Day: {insights['highest_sales_day'].strftime('%Y-%m-%d')} "
                  f"(${insights['highest_sales_amount']:,.2f})\n\n")
        
        file.write("-" * 50 + "\n")
        file.write("ADDITIONAL INSIGHTS:\n")
        file.write("-" * 50 + "\n")
        file.write(f"Total Quantity Sold: {insights['total_quantity_sold']} units\n")
        file.write(f"Average Revenue per Sale: ${insights['avg_revenue_per_sale']:,.2f}\n")
        file.write(f"Number of Unique Products: {insights['unique_products']}\n")
        
        file.write("\n" + "=" * 50 + "\n")
        file.write(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write("=" * 50)
    
    print("✅ Results saved to sales_summary.txt")

def print_insights(insights):
    """Print insights in user-friendly format"""
    print("\n" + "✨" * 25)
    print("SALES DATA INSIGHTS")
    print("✨" * 25)
    
    print(f"\n💰 **Total Revenue:** ${insights['total_revenue']:,.2f}")
    print(f"🏆 **Best-Selling Product:** {insights['best_product']} "
          f"({insights['best_product_quantity']} units sold)")
    print(f"📅 **Highest Sales Day:** {insights['highest_sales_day'].strftime('%Y-%m-%d')} "
          f"(${insights['highest_sales_amount']:,.2f})")
    
    print(f"\n📊 **Additional Metrics:**")
    print(f"   • Total Quantity Sold: {insights['total_quantity_sold']} units")
    print(f"   • Average Revenue per Sale: ${insights['avg_revenue_per_sale']:,.2f}")
    print(f"   • Number of Products: {insights['unique_products']}")

def create_visualizations(df):
    """Create sales trend visualizations (Bonus Challenge)"""
    print("\n📈 Creating visualizations...")
    
    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    
    # 1. Daily Revenue Trend
    daily_revenue = df.groupby('Date')['Revenue ($)'].sum()
    axes[0, 0].plot(daily_revenue.index, daily_revenue.values, marker='o', linewidth=2)
    axes[0, 0].set_title('Daily Revenue Trend', fontsize=14, fontweight='bold')
    axes[0, 0].set_xlabel('Date')
    axes[0, 0].set_ylabel('Revenue ($)')
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # 2. Product Performance (Quantity Sold)
    product_quantity = df.groupby('Product')['Quantity Sold'].sum().sort_values()
    axes[0, 1].barh(product_quantity.index, product_quantity.values, color='skyblue')
    axes[0, 1].set_title('Total Units Sold by Product', fontsize=14, fontweight='bold')
    axes[0, 1].set_xlabel('Quantity Sold')
    
    # 3. Product Revenue Contribution
    product_revenue = df.groupby('Product')['Revenue ($)'].sum()
    colors = plt.cm.Set3(range(len(product_revenue)))
    axes[1, 0].pie(product_revenue.values, labels=product_revenue.index, 
                   autopct='%1.1f%%', colors=colors, startangle=90)
    axes[1, 0].set_title('Revenue Distribution by Product', fontsize=14, fontweight='bold')
    
    # 4. Revenue vs Quantity Scatter
    product_stats = df.groupby('Product').agg({'Quantity Sold': 'sum', 'Revenue ($)': 'sum'})
    axes[1, 1].scatter(product_stats['Quantity Sold'], product_stats['Revenue ($)'], 
                      s=200, alpha=0.6, edgecolors='black')
    
    # Add product labels
    for idx, row in product_stats.iterrows():
        axes[1, 1].annotate(idx, (row['Quantity Sold'], row['Revenue ($)']), 
                           fontsize=9, ha='center')
    
    axes[1, 1].set_title('Revenue vs Quantity Sold by Product', fontsize=14, fontweight='bold')
    axes[1, 1].set_xlabel('Total Quantity Sold')
    axes[1, 1].set_ylabel('Total Revenue ($)')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('sales_visualizations.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("✅ Visualizations saved as 'sales_visualizations.png'")

def main():
    """Main function to execute the analysis"""
    print("=" * 60)
    print("📊 SALES DATA ANALYSIS CHALLENGE")
    print("=" * 60)
    
    # Step 1: Load data
    df = load_and_analyze_data()
    
    # Step 2: Calculate insights
    insights = calculate_insights(df)
    
    # Step 3: Print insights
    print_insights(insights)
    
    # Step 4: Save results
    save_results(insights)
    
    # Step 5: Create visualizations (Bonus Challenge)
    create_visualizations(df)
    
    print("\n" + "✅" * 25)
    print("ANALYSIS COMPLETE!")
    print("✅" * 25)
    print("\n📁 Generated Files:")
    print("   • sales_summary.txt - Text report with insights")
    print("   • sales_visualizations.png - Visual charts")
    print("\n🎯 Key Findings:")
    print(f"   1. Total revenue generated: ${insights['total_revenue']:,.2f}")
    print(f"   2. {insights['best_product']} is the most popular product")
    print(f"   3. Peak sales day: {insights['highest_sales_day'].strftime('%Y-%m-%d')}")

if __name__ == "__main__":
    main()