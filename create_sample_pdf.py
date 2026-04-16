from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_sample_pdf():
    pdf_path = "data/manual.pdf"
    c = canvas.Canvas(pdf_path, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Vehicle Diagnostic Manual")
    
    # Content
    c.setFont("Helvetica", 10)
    y = height - 100
    line_height = 15
    
    content = [
        "ENGINE PROBLEMS",
        "1. Car Not Starting",
        "   Causes: Dead battery, faulty starter, fuel pump issues",
        "   Solution: Check battery voltage, test starter motor, inspect fuel pump",
        "",
        "2. Engine Overheating",
        "   Causes: Low coolant, failed thermostat, broken fan belt",
        "   Solution: Top up coolant, replace thermostat, check fan belt condition",
        "",
        "BRAKE ISSUES",
        "1. Soft Brake Pedal",
        "   Causes: Air in brake lines, worn brake pads, leak in brake fluid",
        "   Solution: Bleed brake lines, replace pads, check for leaks",
        "",
        "2. Brake Noise",
        "   Causes: Worn brake pads, dirty rotors, damaged caliper",
        "   Solution: Replace brake pads, clean rotors, service caliper",
        "",
        "BATTERY PROBLEMS",
        "1. Battery Drains Quickly",
        "   Causes: Faulty alternator, parasitic drain, old battery",
        "   Solution: Test alternator output, check for parasitic loads, replace battery",
        "",
        "2. Battery Warning Light On",
        "   Causes: Low battery charge, weak alternator, loose connection",
        "   Solution: Charge battery, test alternator, check cable connections",
        "",
        "TRANSMISSION ISSUES",
        "1. Transmission Slipping",
        "   Causes: Low fluid, worn clutch, filter clogged",
        "   Solution: Top up fluid, replace clutch, clean/replace filter",
        "",
        "2. Hard Shifts",
        "   Causes: Cold engine, worn engine mounts, transmission control issues",
        "   Solution: Warm up engine, check engine mounts, scan for codes",
    ]
    
    for line in content:
        if y < 50:
            c.showPage()
            c.setFont("Helvetica", 10)
            y = height - 50
        c.drawString(50, y, line)
        y -= line_height
    
    c.save()
    print(f"✅ Sample PDF created at {pdf_path}")

if __name__ == "__main__":
    create_sample_pdf()
