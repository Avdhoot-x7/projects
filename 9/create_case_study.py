"""
Generate Industrial Automation Case Study Report
Using python-docx library
"""

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn

# Output path
OUTPUT_PATH = r"C:\Users\avdho\.minimax-agent\projects/9\Industrial_Automation_Case_Study_Avdhoot.docx"

# Document settings
FONT_NAME = "Times New Roman"
BODY_FONT_SIZE = 12  # 12pt
HEADING1_SIZE = 16
HEADING2_SIZE = 14
HEADING3_SIZE = 12


def create_styles(doc):
    """Create custom styles for academic document"""
    styles = doc.styles

    # Modify Normal style
    normal_style = styles['Normal']
    normal_style.font.name = FONT_NAME
    normal_style.font.size = Pt(BODY_FONT_SIZE)
    normal_style._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.justification = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Create Heading 1 style
    try:
        h1_style = styles['Heading 1']
    except KeyError:
        h1_style = styles.add_style('Heading 1', WD_STYLE_TYPE.PARAGRAPH)

    h1_style.font.name = FONT_NAME
    h1_style.font.size = Pt(HEADING1_SIZE)
    h1_style.font.bold = True
    h1_style.paragraph_format.line_spacing = 1.5
    h1_style.paragraph_format.space_before = Pt(12)
    h1_style.paragraph_format.space_after = Pt(6)
    h1_style.paragraph_format.keep_with_next = True

    # Create Heading 2 style
    try:
        h2_style = styles['Heading 2']
    except KeyError:
        h2_style = styles.add_style('Heading 2', WD_STYLE_TYPE.PARAGRAPH)

    h2_style.font.name = FONT_NAME
    h2_style.font.size = Pt(HEADING2_SIZE)
    h2_style.font.bold = True
    h2_style.paragraph_format.line_spacing = 1.5
    h2_style.paragraph_format.space_before = Pt(10)
    h2_style.paragraph_format.space_after = Pt(4)
    h2_style.paragraph_format.keep_with_next = True

    # Create Heading 3 style
    try:
        h3_style = styles['Heading 3']
    except KeyError:
        h3_style = styles.add_style('Heading 3', WD_STYLE_TYPE.PARAGRAPH)

    h3_style.font.name = FONT_NAME
    h3_style.font.size = Pt(HEADING3_SIZE)
    h3_style.font.bold = True
    h3_style.paragraph_format.line_spacing = 1.5
    h3_style.paragraph_format.space_before = Pt(8)
    h3_style.paragraph_format.space_after = Pt(2)
    h3_style.paragraph_format.keep_with_next = True


def add_heading1(doc, text):
    p = doc.add_paragraph(text, style='Heading 1')
    return p


def add_heading2(doc, text):
    p = doc.add_paragraph(text, style='Heading 2')
    return p


def add_paragraph(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.justification = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p


def add_bullet_point(doc, text):
    p = doc.add_paragraph(style='List Bullet')
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.left_indent = Inches(0.5)
    return p


def add_numbered_item(doc, text):
    p = doc.add_paragraph(style='List Number')
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.left_indent = Inches(0.5)
    return p


def add_reference(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    return p


def add_page_break(doc):
    doc.add_page_break()


def create_cover_page(doc):
    for _ in range(6):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("CASE STUDY REPORT")
    run.font.name = FONT_NAME
    run.font.size = Pt(22)
    run.bold = True
    p.paragraph_format.space_after = Pt(12)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Automated Conveyor Belt System")
    run.font.name = FONT_NAME
    run.font.size = Pt(20)
    run.bold = True
    p.paragraph_format.space_after = Pt(24)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("with PLC Control")
    run.font.name = FONT_NAME
    run.font.size = Pt(16)
    p.paragraph_format.space_after = Pt(48)

    for _ in range(6):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Course: Multidisciplinary Minor V - Industrial Automation & Control")
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    p.paragraph_format.space_after = Pt(6)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Course Code: RAMD 302")
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    p.paragraph_format.space_after = Pt(36)

    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Submitted By:")
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    p.paragraph_format.space_after = Pt(6)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Avdhoot Chakradeo")
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    run.bold = True
    p.paragraph_format.space_after = Pt(6)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Roll Number: 2317034")
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    p.paragraph_format.space_after = Pt(24)

    for _ in range(2):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Rajarambapu Institute of Technology")
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    p.paragraph_format.space_after = Pt(24)

    for _ in range(2):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Academic Year: 2025-26")
    run.font.name = FONT_NAME
    run.font.size = Pt(11)


def create_abstract(doc):
    add_heading1(doc, "Abstract")

    abstract_text = ("This case study presents an automated conveyor belt system controlled by a "
        "Programmable Logic Controller (PLC). The system demonstrates fundamental industrial automation "
        "concepts including sensor integration, actuator control, and sequential logic programming. "
        "Designed for ACSE (Autonomous, Connected, Software, and Engineering) students, this report "
        "provides a comprehensive understanding of how PLCs orchestrate multiple hardware components to "
        "achieve automated material handling in manufacturing environments. The conveyor system employs "
        "proximity sensors for object detection, motors for belt propulsion, and a structured ladder logic "
        "program for sequential operations including object counting, sorting, and emergency stop functions. "
        "This practical application illustrates core principles of industrial automation that form the "
        "foundation of modern smart manufacturing systems.")

    add_paragraph(doc, abstract_text)


def create_toc(doc):
    add_heading1(doc, "Table of Contents")

    p = doc.add_paragraph()
    run = p.add_run("Note: Update this Table of Contents in Microsoft Word by right-clicking and selecting 'Update Field'")
    run.font.name = FONT_NAME
    run.font.size = Pt(BODY_FONT_SIZE)
    run.italic = True
    p.paragraph_format.line_spacing = 1.5

    toc_entries = [
        "1. Introduction",
        "   1.1 Background on Industrial Automation",
        "   1.2 Objectives",
        "2. Literature Review and Theory",
        "   2.1 Industrial Automation Concepts",
        "   2.2 Programmable Logic Controllers (PLC)",
        "   2.3 Sensors in Automation",
        "   2.4 Actuators",
        "3. System Architecture",
        "   3.1 Physical Layer (Hardware Components)",
        "   3.2 Control Layer",
        "   3.3 Interface Layer",
        "4. Working Principle",
        "   4.1 System Start-Up",
        "   4.2 Normal Operating Mode",
        "   4.3 Emergency Stop Condition",
        "5. Components Description",
        "   5.1 PLC (Programmable Logic Controller)",
        "   5.2 Conveyor Belt Assembly",
        "   5.3 Sensors",
        "   5.4 Drive Motor",
        "6. Control Logic and Flowchart",
        "   6.1 Ladder Logic Overview",
        "   6.2 Control Logic Description",
        "   6.3 Sequential Function Chart",
        "   6.4 Flowchart Description",
        "7. Advantages and Applications",
        "   7.1 Advantages of Automated Conveyor Systems",
        "   7.2 Industrial Applications",
        "8. Limitations",
        "   8.1 Technical Limitations",
        "   8.2 Operational Limitations",
        "   8.3 Economic Considerations",
        "9. Conclusion",
        "10. References"
    ]

    for entry in toc_entries:
        p = doc.add_paragraph()
        run = p.add_run(entry)
        run.font.name = FONT_NAME
        run.font.size = Pt(BODY_FONT_SIZE)
        p.paragraph_format.line_spacing = 1.5


def create_introduction(doc):
    add_heading1(doc, "1. Introduction")

    add_heading2(doc, "1.1 Background on Industrial Automation")
    add_paragraph(doc, "Industrial automation represents the cornerstone of modern manufacturing, enabling organizations to achieve unprecedented levels of productivity, consistency, and efficiency. The integration of automated systems in production facilities has revolutionized how goods are manufactured, processed, and distributed across global supply chains. At its core, industrial automation involves the use of control systems such as PLCs, computers, and robotics to operate various production machinery and processes, thereby reducing the need for human intervention in repetitive and potentially hazardous tasks.")
    add_paragraph(doc, "The evolution of automation technology spans from early mechanical systems and pneumatic controls to today's sophisticated computer-based control networks. Modern automation architectures incorporate multiple layers of control, from field-level sensors and actuators through supervisory control systems to enterprise-level manufacturing execution systems. This hierarchical structure enables real-time monitoring and control while maintaining the flexibility required in dynamic production environments.")

    add_heading2(doc, "1.2 Objectives")
    add_paragraph(doc, "This case study aims to achieve the following educational objectives:")
    add_bullet_point(doc, "Understand the fundamental principles of industrial automation systems")
    add_bullet_point(doc, "Analyze the role and functionality of Programmable Logic Controllers (PLCs) in automated control")
    add_bullet_point(doc, "Examine the integration of sensors and actuators in a conveyor belt system")
    add_bullet_point(doc, "Develop skills in reading and interpreting ladder logic diagrams")
    add_bullet_point(doc, "Evaluate the advantages and limitations of automated conveyor systems")


def create_literature_review(doc):
    add_heading1(doc, "2. Literature Review and Theory")

    add_heading2(doc, "2.1 Industrial Automation Concepts")
    add_paragraph(doc, "Industrial automation encompasses the use of control systems and information technologies to handle different processes and machinery in an industry, reducing manual interventions and enhancing system performance. The key components of any automated system include:")
    add_bullet_point(doc, "Controllers: The brain of the automation system that executes control logic")
    add_bullet_point(doc, "Sensors: Devices that detect physical parameters and convert them to electrical signals")
    add_bullet_point(doc, "Actuators: Components that execute control commands to affect the physical world")
    add_bullet_point(doc, "Human-Machine Interfaces (HMI): Allow operators to monitor and interact with the system")

    add_heading2(doc, "2.2 Programmable Logic Controllers (PLC)")
    add_paragraph(doc, "A Programmable Logic Controller (PLC) is a specialized industrial computer designed for real-time control of manufacturing processes. Unlike general-purpose computers, PLCs are engineered to operate in harsh industrial environments with temperature extremes, electrical noise, and mechanical vibration.")
    add_paragraph(doc, "The fundamental characteristics of PLCs include:")
    add_bullet_point(doc, "Rugged design suitable for industrial environments")
    add_bullet_point(doc, "Real-time operation with deterministic response times")
    add_bullet_point(doc, "Modular architecture for flexible I/O configuration")
    add_bullet_point(doc, "Programming languages including Ladder Logic, Function Block, and Structured Text")

    add_heading2(doc, "2.3 Sensors in Automation")
    add_paragraph(doc, "Sensors serve as the eyes and ears of automated systems, converting physical phenomena into electrical signals that controllers can process. Common sensors used in conveyor systems include:")
    add_bullet_point(doc, "Proximity Sensors: Detect the presence or absence of objects without physical contact")
    add_bullet_point(doc, "Photoelectric Sensors: Use light beams to detect objects across defined sensing distances")
    add_bullet_point(doc, "Limit Switches: Mechanical devices that produce signals when actuated by physical contact")
    add_bullet_point(doc, "Encoders: Provide position and speed feedback for motor control applications")

    add_heading2(doc, "2.4 Actuators")
    add_paragraph(doc, "Actuators are the muscles of automated systems, converting control signals into physical actions. In conveyor systems, the primary actuators include:")
    add_bullet_point(doc, "Electric Motors: Drive the conveyor belt at controlled speeds")
    add_bullet_point(doc, "Pneumatic Cylinders: Provide linear motion for sorting gates and pushers")
    add_bullet_point(doc, "Solenoids: Control valve positions in hydraulic and pneumatic systems")


def create_system_architecture(doc):
    add_heading1(doc, "3. System Architecture")
    add_paragraph(doc, "The automated conveyor belt system comprises several integrated components that work together to achieve material handling objectives. The system architecture can be organized into three primary layers:")

    add_heading2(doc, "3.1 Physical Layer (Hardware Components)")
    add_paragraph(doc, "The physical layer consists of all tangible equipment that forms the conveyor system:")
    add_bullet_point(doc, "Conveyor Belt: A continuous loop of material handling surface powered by an electric motor")
    add_bullet_point(doc, "Drive Motor: 3-phase induction motor providing rotational force to drive pulley")
    add_bullet_point(doc, "PLC Controller: Siemens S7-1200 or equivalent industrial controller")
    add_bullet_point(doc, "Sensor Array: Proximity and photoelectric sensors for object detection and positioning")
    add_bullet_point(doc, "Control Panel: Housing PLC, power supplies, and operator interface components")

    add_heading2(doc, "3.2 Control Layer")
    add_paragraph(doc, "The control layer implements the decision-making logic that governs system behavior:")
    add_bullet_point(doc, "PLC Program: Ladder logic instructions defining operational sequences")
    add_bullet_point(doc, "I/O Mapping: Configuration of input and output addresses for sensors and actuators")
    add_bullet_point(doc, "Communication: Ethernet/IP or Profinet links for HMI connectivity")

    add_heading2(doc, "3.3 Interface Layer")
    add_paragraph(doc, "The interface layer enables human interaction and system monitoring:")
    add_bullet_point(doc, "HMI Panel: Touch screen display for status indication and manual control")
    add_bullet_point(doc, "Indicator Lights: Visual feedback for system state and alarm conditions")
    add_bullet_point(doc, "Emergency Stop: Hardware-level safety intervention capability")


def create_working_principle(doc):
    add_heading1(doc, "4. Working Principle")
    add_paragraph(doc, "The automated conveyor belt system operates through a coordinated sequence of events controlled by the PLC program. The working principle can be described in the following operational phases:")

    add_heading2(doc, "4.1 System Start-Up")
    add_paragraph(doc, "When the system is energized, the PLC executes initialization routines that verify all components are operational. The start-up sequence includes:")
    add_numbered_item(doc, "PLC performs self-diagnostic checks on input and output modules")
    add_numbered_item(doc, "All outputs are set to safe default states (conveyor stopped)")
    add_numbered_item(doc, "HMI displays ready status and awaits operator command")
    add_numbered_item(doc, "Proximity sensors confirm belt position at home reference")

    add_heading2(doc, "4.2 Normal Operating Mode")
    add_paragraph(doc, "During normal operation, the conveyor system follows this repetitive sequence:")
    add_numbered_item(doc, "Object detection sensor monitors incoming items on the conveyor")
    add_numbered_item(doc, "When object is detected, counter increments and timer starts")
    add_numbered_item(doc, "Object travels along conveyor to the sorting station")
    add_numbered_item(doc, "Secondary sensor confirms object arrival at sorting position")
    add_numbered_item(doc, "Sorting actuator activates based on object type (determined by sensor pattern)")
    add_numbered_item(doc, "Object is diverted to appropriate collection bin")
    add_numbered_item(doc, "Process repeats for subsequent objects")

    add_heading2(doc, "4.3 Emergency Stop Condition")
    add_paragraph(doc, "When an emergency stop is triggered, the PLC immediately de-energizes all outputs, stopping the conveyor motor and retracting any pneumatic actuators to safe positions. The emergency stop condition can be activated by:")
    add_bullet_point(doc, "Manual emergency stop button pressed by operator")
    add_bullet_point(doc, "Conveyor belt misalignment detected by safety switch")
    add_bullet_point(doc, "PLC detecting motor overload condition")


def create_components_description(doc):
    add_heading1(doc, "5. Components Description")

    add_heading2(doc, "5.1 PLC (Programmable Logic Controller)")
    add_paragraph(doc, "The PLC serves as the central control unit of the conveyor system. A typical specification includes:")
    add_bullet_point(doc, "Processor: 32-bit CPU with scan times less than 1ms per 1000 instructions")
    add_bullet_point(doc, "Memory: 100KB work memory, 4MB load memory for program storage")
    add_bullet_point(doc, "Digital Inputs: 16 x 24V DC inputs for sensor connections")
    add_bullet_point(doc, "Digital Outputs: 12 x 24V DC outputs for actuator control")
    add_bullet_point(doc, "Communication: Ethernet port for programming and HMI interface")

    add_heading2(doc, "5.2 Conveyor Belt Assembly")
    add_paragraph(doc, "The conveyor belt assembly consists of:")
    add_bullet_point(doc, "Belt: PVC or rubber material, 500mm width, endless loop construction")
    add_bullet_point(doc, "Drive Pulley: 200mm diameter, crowned surface for belt tracking")
    add_bullet_point(doc, "Idler Pulleys: Support the return belt and maintain tension")
    add_bullet_point(doc, "Frame: Aluminum extrusion or steel channel structure")

    add_heading2(doc, "5.3 Sensors")
    add_paragraph(doc, "Object Detection Sensor (Photoelectric):")
    add_bullet_point(doc, "Type: Diffuse reflective photoelectric sensor")
    add_bullet_point(doc, "Sensing Range: 100mm to 800mm adjustable")
    add_bullet_point(doc, "Response Time: Less than 1ms")
    add_bullet_point(doc, "Output: PNP transistor, 24V DC")
    add_paragraph(doc, "Position Reference Sensor (Proximity):")
    add_bullet_point(doc, "Type: Inductive proximity sensor")
    add_bullet_point(doc, "Sensing Distance: 8mm flush mount")
    add_bullet_point(doc, "Housing: M18 threaded cylindrical")
    add_bullet_point(doc, "Output: PNP normally open")

    add_heading2(doc, "5.4 Drive Motor")
    add_paragraph(doc, "The drive motor specifications:")
    add_bullet_point(doc, "Type: 3-phase squirrel cage induction motor")
    add_bullet_point(doc, "Power Rating: 1.5 kW (2 HP)")
    add_bullet_point(doc, "Speed: 1420 RPM at 50Hz")
    add_bullet_point(doc, "Voltage: 400V AC, 50Hz")
    add_bullet_point(doc, "Motor Starter: Direct-on-line with overload protection")


def create_control_logic(doc):
    add_heading1(doc, "6. Control Logic and Flowchart")

    add_heading2(doc, "6.1 Ladder Logic Overview")
    add_paragraph(doc, "Ladder Logic is the predominant programming language for PLCs in industrial automation due to its visual representation of electrical relay circuits. The ladder logic for the conveyor system implements the following control functions:")

    add_heading2(doc, "6.2 Control Logic Description")
    add_paragraph(doc, "The control logic is organized into the following program segments:")
    add_paragraph(doc, "Segment 1 - System Start/Stop:")
    add_bullet_point(doc, "Start pushbutton (I0.0) activates the system enable bit (M0.0)")
    add_bullet_point(doc, "Stop pushbutton (I0.1) resets the system enable bit")
    add_bullet_point(doc, "Emergency stop (I0.2) triggers immediate shutdown sequence")
    add_paragraph(doc, "Segment 2 - Conveyor Control:")
    add_bullet_point(doc, "Conveyor motor output (Q0.0) enabled when system running and no fault")
    add_bullet_point(doc, "Motor overload feedback (I0.3) triggers fault shutdown")
    add_paragraph(doc, "Segment 3 - Object Detection and Counting:")
    add_bullet_point(doc, "Detection sensor (I0.4) increments counter on rising edge")
    add_bullet_point(doc, "Count value stored in counter preset for batch quantity")
    add_paragraph(doc, "Segment 4 - Sorting Control:")
    add_bullet_point(doc, "Sorting solenoid output (Q0.1) pulsed for fixed duration")
    add_bullet_point(doc, "Timer (TON) ensures proper sorting cycle completion")

    add_heading2(doc, "6.3 Sequential Function Chart")
    add_paragraph(doc, "The system operation follows a defined state sequence:")
    add_bullet_point(doc, "Step 1: IDLE - System waiting for start command")
    add_bullet_point(doc, "Step 2: RUNNING - Conveyor operational, monitoring for objects")
    add_bullet_point(doc, "Step 3: DETECT - Object detected, increment counter")
    add_bullet_point(doc, "Step 4: SORT - Activate sorting mechanism")
    add_bullet_point(doc, "Step 5: RETURN - Complete sorting action, return to RUNNING")

    add_heading2(doc, "6.4 Flowchart Description")
    add_paragraph(doc, "The flowchart illustrates the decision-making process in the PLC program. Starting from system initialization, the program continuously monitors the start signal. When activated, the conveyor motor engages. The program then enters a continuous monitoring loop, checking for object detection signals. Upon detection, the system determines sorting requirements and activates the appropriate sorting mechanism. The process continues until a stop signal is received or an emergency condition is detected, at which point the system enters a safe shutdown sequence.")


def create_advantages_applications(doc):
    add_heading1(doc, "7. Advantages and Applications")

    add_heading2(doc, "7.1 Advantages of Automated Conveyor Systems")
    add_paragraph(doc, "Automated conveyor belt systems with PLC control offer numerous benefits:")
    add_bullet_point(doc, "Increased Productivity: Continuous operation without fatigue-related slowdowns")
    add_bullet_point(doc, "Consistent Quality: Uniform handling ensures product quality consistency")
    add_bullet_point(doc, "Labor Cost Reduction: Reduced manual material handling requirements")
    add_bullet_point(doc, "Flexibility: Easy reprogramming adapts system to different products")
    add_bullet_point(doc, "Safety: Reduced human exposure to hazardous working conditions")
    add_bullet_point(doc, "Integration: Seamlessly connects with other automated equipment")
    add_bullet_point(doc, "Data Collection: Built-in sensors enable production monitoring and analytics")

    add_heading2(doc, "7.2 Industrial Applications")
    add_paragraph(doc, "Conveyor systems with PLC control find application across numerous industries:")
    add_bullet_point(doc, "Automotive Manufacturing: Assembly line component transport and sorting")
    add_bullet_point(doc, "Food and Beverage: Processing, packaging, and labeling operations")
    add_bullet_point(doc, "Pharmaceuticals: Cleanroom material handling and inspection")
    add_bullet_point(doc, "E-commerce Logistics: Warehouse picking, sorting, and shipping operations")
    add_bullet_point(doc, "Electronics Assembly: PCB handling and component placement")
    add_bullet_point(doc, "Mining and Aggregates: Raw material transport and processing")


def create_limitations(doc):
    add_heading1(doc, "8. Limitations")
    add_paragraph(doc, "Despite their advantages, automated conveyor systems have certain limitations that must be considered during system design and implementation:")

    add_heading2(doc, "8.1 Technical Limitations")
    add_bullet_point(doc, "Fixed Routing: Products can only travel along predetermined conveyor paths")
    add_bullet_point(doc, "Speed Constraints: Maximum belt speed limited by product stability requirements")
    add_bullet_point(doc, "Size Limitations: Products must fit within conveyor width and clearance specifications")
    add_bullet_point(doc, "Single Point of Failure: Conveyor breakdown halts entire production line without buffering")
    add_bullet_point(doc, "Initial Investment: Significant capital cost for equipment, installation, and programming")

    add_heading2(doc, "8.2 Operational Limitations")
    add_bullet_point(doc, "Maintenance Requirements: Regular maintenance needed for belts, motors, and sensors")
    add_bullet_point(doc, "Environmental Sensitivity: Performance affected by dust, moisture, and temperature")
    add_bullet_point(doc, "Product Damage Risk: Delicate items may be damaged during conveyor transport")
    add_bullet_point(doc, "Changeover Time: Product changeovers may require mechanical adjustments")

    add_heading2(doc, "8.3 Economic Considerations")
    add_paragraph(doc, "The economic viability of conveyor automation depends on:")
    add_bullet_point(doc, "Production Volume: High volumes necessary to justify automation investment")
    add_bullet_point(doc, "Labor Costs: Cost-benefit more favorable in high-wage regions")
    add_bullet_point(doc, "Downtime Costs: Production loss during maintenance or failures")


def create_conclusion(doc):
    add_heading1(doc, "9. Conclusion")
    add_paragraph(doc, "This case study has presented a comprehensive examination of an automated conveyor belt system with PLC control, demonstrating fundamental principles of industrial automation relevant to ACSE students. The analysis has revealed several key insights:")
    add_paragraph(doc, "The integration of PLCs with sensors and actuators creates powerful automated systems capable of executing complex material handling sequences with precision and reliability. The ladder logic programming approach provides an accessible method for implementing sequential control algorithms, making PLC-based automation an ideal learning platform for engineering students.")
    add_paragraph(doc, "The conveyor system architecture demonstrates how modular components can be integrated to achieve flexible automation solutions. The separation of physical, control, and interface layers facilitates system troubleshooting and modification, essential skills for automation professionals.")
    add_paragraph(doc, "While automated conveyor systems offer substantial benefits in productivity and consistency, practical considerations including initial investment, maintenance requirements, and operational limitations must guide implementation decisions. Understanding these trade-offs prepares students to make informed engineering judgments in their careers.")
    add_paragraph(doc, "The knowledge gained from this case study provides a foundation for exploring more advanced automation topics including robotics integration, distributed control systems, and Industry 4.0 concepts. As manufacturing continues to evolve toward smart factories with connected systems, the fundamental principles demonstrated in this simple conveyor system remain essential building blocks for complex automation solutions.")


def create_references(doc):
    add_heading1(doc, "10. References")
    add_reference(doc, "1. Bolton, W. (2015). Programmable Logic Controllers. Newnes.")
    add_reference(doc, "2. Petruzela, L. (2019). Industrial Automation. Goodheart-Willcox.")
    add_reference(doc, "3. Siemens AG. (2020). SIMATIC S7-1200 System Manual. Siemens.")
    add_reference(doc, "4. Hughes, T. (2017). Programmable Logic Controllers. Academic Press.")
    add_reference(doc, "5. Laplante, P. (2018). Real-Time Systems Design and Analysis. Wiley.")
    add_reference(doc, "6. Rajput, R.K. (2016). Industrial Automation and Robotics. S. Chand Publishing.")
    add_reference(doc, "7. Stenerson, J. (2018). Fundamentals of Programmable Logic Controllers, Sensors, and Communications. Pearson.")


def main():
    print("Creating Industrial Automation Case Study Report...")

    doc = Document()

    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    create_styles(doc)

    create_cover_page(doc)
    add_page_break(doc)

    create_abstract(doc)
    add_page_break(doc)

    create_toc(doc)
    add_page_break(doc)

    create_introduction(doc)
    add_page_break(doc)

    create_literature_review(doc)
    add_page_break(doc)

    create_system_architecture(doc)
    add_page_break(doc)

    create_working_principle(doc)
    add_page_break(doc)

    create_components_description(doc)
    add_page_break(doc)

    create_control_logic(doc)
    add_page_break(doc)

    create_advantages_applications(doc)
    add_page_break(doc)

    create_limitations(doc)
    add_page_break(doc)

    create_conclusion(doc)
    add_page_break(doc)

    create_references(doc)

    doc.save(OUTPUT_PATH)
    print(f"Document saved successfully to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()