from mcp.server.fastmcp import FastMCP
from typing import Dict, List, Any, Optional
import openpyxl
from openpyxl import Workbook, load_workbook
from openpyxl.utils import get_column_letter
import os

# Create an MCP server
mcp = FastMCP("excelMCP")

# --------------------------------------------------
# Excel Tools
# --------------------------------------------------

@mcp.tool()
def read_excel_sheet(
    file_path: str,
    sheet_name: Optional[str] = None,
    start_row: int = 1,
    end_row: Optional[int] = None,
    start_col: int = 1,
    end_col: Optional[int] = None
) -> Dict:
    """
    Read data from an Excel file.
    
    Args:
        file_path: Path to the Excel file
        sheet_name: Name of the sheet to read (if None, reads the active sheet)
        start_row: Starting row number (1-based index, default: 1)
        end_row: Ending row number (if None, reads all rows)
        start_col: Starting column number (1-based index, default: 1)
        end_col: Ending column number (if None, reads all columns)
    
    Returns:
        Dict containing success status, data, headers, and metadata
    """
    try:
        # Check if file exists
        if not os.path.exists(file_path):
            return {
                "success": False,
                "error": f"File not found: {file_path}"
            }
        
        # Load the workbook
        workbook = load_workbook(filename=file_path, data_only=True)
        
        # Get the sheet
        if sheet_name:
            if sheet_name not in workbook.sheetnames:
                return {
                    "success": False,
                    "error": f"Sheet '{sheet_name}' not found. Available sheets: {workbook.sheetnames}"
                }
            sheet = workbook[sheet_name]
        else:
            sheet = workbook.active
        
        # Determine the range to read
        max_row = end_row if end_row else sheet.max_row
        max_col = end_col if end_col else sheet.max_column
        
        # Read data
        data = []
        for row_idx, row in enumerate(sheet.iter_rows(
            min_row=start_row,
            max_row=max_row,
            min_col=start_col,
            max_col=max_col,
            values_only=True
        ), start=start_row):
            data.append({
                "row": row_idx,
                "values": list(row)
            })
        
        workbook.close()
        
        return {
            "success": True,
            "file_path": file_path,
            "sheet_name": sheet.title,
            "total_rows": len(data),
            "total_columns": max_col - start_col + 1,
            "data": data,
            "available_sheets": workbook.sheetnames
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Error reading Excel file: {str(e)}"
        }


@mcp.tool()
def read_excel_with_headers(
    file_path: str,
    sheet_name: Optional[str] = None,
    header_row: int = 1
) -> Dict:
    """
    Read data from an Excel file with headers, returning data as list of dictionaries.
    
    Args:
        file_path: Path to the Excel file
        sheet_name: Name of the sheet to read (if None, reads the active sheet)
        header_row: Row number containing headers (1-based index, default: 1)
    
    Returns:
        Dict containing success status, data with headers, and metadata
    """
    try:
        # Check if file exists
        if not os.path.exists(file_path):
            return {
                "success": False,
                "error": f"File not found: {file_path}"
            }
        
        # Load the workbook
        workbook = load_workbook(filename=file_path, data_only=True)
        
        # Get the sheet
        if sheet_name:
            if sheet_name not in workbook.sheetnames:
                return {
                    "success": False,
                    "error": f"Sheet '{sheet_name}' not found. Available sheets: {workbook.sheetnames}"
                }
            sheet = workbook[sheet_name]
        else:
            sheet = workbook.active
        
        # Read headers
        headers = []
        for cell in sheet[header_row]:
            headers.append(cell.value if cell.value else f"Column_{cell.column}")
        
        # Read data rows
        data = []
        for row_idx, row in enumerate(sheet.iter_rows(
            min_row=header_row + 1,
            max_row=sheet.max_row,
            values_only=True
        ), start=header_row + 1):
            row_dict = {"row_number": row_idx}
            for idx, value in enumerate(row):
                if idx < len(headers):
                    row_dict[headers[idx]] = value
            data.append(row_dict)
        
        workbook.close()
        
        return {
            "success": True,
            "file_path": file_path,
            "sheet_name": sheet.title,
            "headers": headers,
            "total_rows": len(data),
            "data": data
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Error reading Excel file: {str(e)}"
        }


@mcp.tool()
def write_excel_cell(
    file_path: str,
    row: int,
    column: int,
    value: Any,
    sheet_name: Optional[str] = None,
    create_if_missing: bool = False
) -> Dict:
    """
    Write a value to a specific cell in an Excel file.
    
    Args:
        file_path: Path to the Excel file
        row: Row number (1-based index)
        column: Column number (1-based index)
        value: Value to write to the cell
        sheet_name: Name of the sheet (if None, uses the active sheet)
        create_if_missing: If True, creates the file/sheet if it doesn't exist
    
    Returns:
        Dict containing success status and details
    """
    try:
        # Check if file exists
        if os.path.exists(file_path):
            workbook = load_workbook(filename=file_path)
        elif create_if_missing:
            workbook = Workbook()
            # Remove default sheet if we're creating a new workbook with a specific sheet name
            if sheet_name and "Sheet" in workbook.sheetnames:
                del workbook["Sheet"]
        else:
            return {
                "success": False,
                "error": f"File not found: {file_path}. Set create_if_missing=True to create it."
            }
        
        # Get or create the sheet
        if sheet_name:
            if sheet_name in workbook.sheetnames:
                sheet = workbook[sheet_name]
            elif create_if_missing:
                sheet = workbook.create_sheet(sheet_name)
            else:
                workbook.close()
                return {
                    "success": False,
                    "error": f"Sheet '{sheet_name}' not found. Set create_if_missing=True to create it."
                }
        else:
            sheet = workbook.active
        
        # Write the value
        sheet.cell(row=row, column=column, value=value)
        
        # Save the workbook
        workbook.save(file_path)
        workbook.close()
        
        return {
            "success": True,
            "message": f"Successfully wrote value to cell ({row}, {column})",
            "file_path": file_path,
            "sheet_name": sheet.title,
            "row": row,
            "column": column,
            "column_letter": get_column_letter(column),
            "value": value
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Error writing to Excel file: {str(e)}"
        }


@mcp.tool()
def write_excel_row(
    file_path: str,
    row: int,
    values: List[Any],
    sheet_name: Optional[str] = None,
    start_column: int = 1,
    create_if_missing: bool = False
) -> Dict:
    """
    Write multiple values to a row in an Excel file.
    
    Args:
        file_path: Path to the Excel file
        row: Row number (1-based index)
        values: List of values to write
        sheet_name: Name of the sheet (if None, uses the active sheet)
        start_column: Starting column number (1-based index, default: 1)
        create_if_missing: If True, creates the file/sheet if it doesn't exist
    
    Returns:
        Dict containing success status and details
    """
    try:
        # Check if file exists
        if os.path.exists(file_path):
            workbook = load_workbook(filename=file_path)
        elif create_if_missing:
            workbook = Workbook()
            if sheet_name and "Sheet" in workbook.sheetnames:
                del workbook["Sheet"]
        else:
            return {
                "success": False,
                "error": f"File not found: {file_path}. Set create_if_missing=True to create it."
            }
        
        # Get or create the sheet
        if sheet_name:
            if sheet_name in workbook.sheetnames:
                sheet = workbook[sheet_name]
            elif create_if_missing:
                sheet = workbook.create_sheet(sheet_name)
            else:
                workbook.close()
                return {
                    "success": False,
                    "error": f"Sheet '{sheet_name}' not found. Set create_if_missing=True to create it."
                }
        else:
            sheet = workbook.active
        
        # Write the values
        for idx, value in enumerate(values):
            sheet.cell(row=row, column=start_column + idx, value=value)
        
        # Save the workbook
        workbook.save(file_path)
        workbook.close()
        
        return {
            "success": True,
            "message": f"Successfully wrote {len(values)} values to row {row}",
            "file_path": file_path,
            "sheet_name": sheet.title,
            "row": row,
            "start_column": start_column,
            "values_written": len(values)
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Error writing to Excel file: {str(e)}"
        }


@mcp.tool()
def update_excel_by_header(
    file_path: str,
    row_number: int,
    column_header: str,
    value: Any,
    sheet_name: Optional[str] = None,
    header_row: int = 1
) -> Dict:
    """
    Update a cell value by specifying the row number and column header name.
    
    Args:
        file_path: Path to the Excel file
        row_number: Row number to update (1-based index, actual data row including header)
        column_header: Name of the column header
        value: Value to write
        sheet_name: Name of the sheet (if None, uses the active sheet)
        header_row: Row number containing headers (1-based index, default: 1)
    
    Returns:
        Dict containing success status and details
    """
    try:
        # Check if file exists
        if not os.path.exists(file_path):
            return {
                "success": False,
                "error": f"File not found: {file_path}"
            }
        
        # Load the workbook
        workbook = load_workbook(filename=file_path)
        
        # Get the sheet
        if sheet_name:
            if sheet_name not in workbook.sheetnames:
                workbook.close()
                return {
                    "success": False,
                    "error": f"Sheet '{sheet_name}' not found. Available sheets: {workbook.sheetnames}"
                }
            sheet = workbook[sheet_name]
        else:
            sheet = workbook.active
        
        # Find the column index for the header
        column_index = None
        for cell in sheet[header_row]:
            if cell.value == column_header:
                column_index = cell.column
                break
        
        if column_index is None:
            workbook.close()
            headers = [cell.value for cell in sheet[header_row]]
            return {
                "success": False,
                "error": f"Column header '{column_header}' not found. Available headers: {headers}"
            }
        
        # Update the cell
        old_value = sheet.cell(row=row_number, column=column_index).value
        sheet.cell(row=row_number, column=column_index, value=value)
        
        # Save the workbook
        workbook.save(file_path)
        workbook.close()
        
        return {
            "success": True,
            "message": f"Successfully updated cell at row {row_number}, column '{column_header}'",
            "file_path": file_path,
            "sheet_name": sheet.title,
            "row": row_number,
            "column": column_index,
            "column_header": column_header,
            "old_value": old_value,
            "new_value": value
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Error updating Excel file: {str(e)}"
        }


@mcp.tool()
def get_excel_info(file_path: str) -> Dict:
    """
    Get information about an Excel file including sheet names and dimensions.
    
    Args:
        file_path: Path to the Excel file
    
    Returns:
        Dict containing file information
    """
    try:
        # Check if file exists
        if not os.path.exists(file_path):
            return {
                "success": False,
                "error": f"File not found: {file_path}"
            }
        
        # Load the workbook
        workbook = load_workbook(filename=file_path, read_only=True, data_only=True)
        
        # Get information about each sheet
        sheets_info = []
        for sheet_name in workbook.sheetnames:
            sheet = workbook[sheet_name]
            sheets_info.append({
                "name": sheet_name,
                "max_row": sheet.max_row,
                "max_column": sheet.max_column,
                "dimensions": sheet.dimensions
            })
        
        workbook.close()
        
        return {
            "success": True,
            "file_path": file_path,
            "total_sheets": len(sheets_info),
            "sheets": sheets_info
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Error reading Excel file info: {str(e)}"
        }


if __name__ == "__main__":
    # Run the MCP server
    mcp.run(transport='stdio')
