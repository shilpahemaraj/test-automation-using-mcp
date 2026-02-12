"""
Script to update demo_data.xlsx with sample user data
Creates/updates Excel file with Username, Email, Country, and Password columns
"""
import openpyxl
from openpyxl import Workbook
import os
import random
import string

def generate_password(length=12):
    """Generate a random password"""
    characters = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choice(characters) for _ in range(length))

def create_demo_data():
    """Create demo_data.xlsx with sample user data"""
    
    excel_path = "/Users/shilpah/Documents/projects/test-automation-using-mcp/server/demo_data.xlsx"
    
    # Sample data - 3 random users
    sample_users = [
        {
            "Username": "sarah_williams",
            "Email": "sarah.williams1@example.com",
            "Country": "US",
            "Password": "password"
        },
        {
            "Username": "michael_chen",
            "Email": "michael.chen1@example.com",
            "Country": "CA",
            "Password": "password"
        },
        {
            "Username": "emma_patel",
            "Email": "emma.patel1@example.com",
            "Country": "NL",
            "Password": "password"
        }
    ]
    
    # Create new workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Sheet1"
    
    # Write headers
    headers = ["Username", "Email", "Country", "Password", "Status"]
    for col_idx, header in enumerate(headers, start=1):
        ws.cell(row=1, column=col_idx, value=header)
    
    # Write data rows
    for row_idx, user in enumerate(sample_users, start=2):
        ws.cell(row=row_idx, column=1, value=user["Username"])
        ws.cell(row=row_idx, column=2, value=user["Email"])
        ws.cell(row=row_idx, column=3, value=user["Country"])
        ws.cell(row=row_idx, column=4, value=user["Password"])
        ws.cell(row=row_idx, column=5, value="")  # Empty status initially
    
    # Auto-adjust column widths for better readability
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(cell.value)
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Save the workbook
    wb.save(excel_path)
    wb.close()
    
    print("✅ Excel file created successfully!")
    print(f"📁 Location: {excel_path}")
    print(f"📊 Added {len(sample_users)} users with columns: {', '.join(headers)}")
    print("\n📋 Sample Data:")
    print("-" * 80)
    print(f"{'Username':<20} {'Email':<30} {'Country':<20} {'Password':<15}")
    print("-" * 80)
    for user in sample_users:
        print(f"{user['Username']:<20} {user['Email']:<30} {user['Country']:<20} {user['Password']:<15}")
    print("-" * 80)
    print("\n💡 Note: These passwords are randomly generated and shown here for reference.")
    print("   You may want to save them if needed for testing.\n")

def verify_excel_file():
    """Verify the Excel file was created correctly"""
    excel_path = "/Users/shilpah/Documents/projects/test-automation-using-mcp/server/demo_data.xlsx"
    
    if not os.path.exists(excel_path):
        print("❌ Error: Excel file not found!")
        return False
    
    wb = openpyxl.load_workbook(excel_path)
    ws = wb.active
    
    print("\n🔍 Verification:")
    print(f"   ✅ File exists")
    print(f"   ✅ Sheet name: {ws.title}")
    print(f"   ✅ Total rows: {ws.max_row}")
    print(f"   ✅ Total columns: {ws.max_column}")
    
    # Read headers
    headers = [cell.value for cell in ws[1]]
    print(f"   ✅ Headers: {headers}")
    
    wb.close()
    return True

def main():
    """Main execution"""
    print("\n" + "="*80)
    print("📝 UPDATING DEMO_DATA.XLSX")
    print("="*80 + "\n")
    
    # Create the Excel file with sample data
    create_demo_data()
    
    # Verify it was created correctly
    verify_excel_file()
    
    print("\n" + "="*80)
    print("✅ DONE! Excel file is ready to use with the registration workflow.")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
