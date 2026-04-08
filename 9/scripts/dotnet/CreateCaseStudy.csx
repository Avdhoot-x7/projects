// CreateCaseStudy.csx - Generate Industrial Automation Case Study Report
#r "nuget: DocumentFormat.OpenXml, 3.2.0"

using DocumentFormat.OpenXml;
using DocumentFormat.OpenXml.Packaging;
using DocumentFormat.OpenXml.Wordprocessing;
using System.IO;

// Output path
string outputPath = @"C:\Users\avdho\.minimax-agent\projects/9/Industrial_Automation_Case_Study_Avdhoot.docx";

// Academic document settings
const string FONT_NAME = "Times New Roman";
const int BODY_FONT_SIZE = 24; // 12pt in half-points
const int TITLE_FONT_SIZE = 36; // 18pt for cover title
const int HEADING1_SIZE = 32; // 16pt
const int HEADING2_SIZE = 28; // 14pt
const int HEADING3_SIZE = 24; // 12pt

// Line spacing: 1.5 = 360 (in 240ths)
const string LINE_SPACING = "360";
const string LINE_SPACING_RULE = "auto";

// Page margins (1 inch = 1440 DXA)
const uint MARGIN = 1440;
const uint PAGE_WIDTH = 12240; // Letter width in DXA
const uint PAGE_HEIGHT = 15840; // Letter height in DXA

using var doc = WordprocessingDocument.Create(outputPath, WordprocessingDocumentType.Document);
var mainPart = doc.AddMainDocumentPart();

// ─────────────────────────────────────────────────────────────────
// Create Style Definitions
// ─────────────────────────────────────────────────────────────────
var stylesPart = mainPart.AddNewPart<StyleDefinitionsPart>();
stylesPart.Styles = new Styles();
CreateAcademicStyles(stylesPart.Styles);
stylesPart.Styles.Save();

// ─────────────────────────────────────────────────────────────────
// Document Settings
// ─────────────────────────────────────────────────────────────────
var settingsPart = mainPart.AddNewPart<DocumentSettingsPart>();
settingsPart.Settings = new Settings(
    new UpdateFieldsOnOpen { Val = true }
);
settingsPart.Settings.Save();

// ─────────────────────────────────────────────────────────────────
// Create Body
// ─────────────────────────────────────────────────────────────────
var body = new Body();

// Section 1: Cover Page (no header/footer, centered content)
body.Append(CreateCoverPage());
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 2: Abstract
body.Append(CreateHeading1("Abstract"));
body.Append(CreateParagraph("This case study presents an automated conveyor belt system controlled by a Programmable Logic Controller (PLC). The system demonstrates fundamental industrial automation concepts including sensor integration, actuator control, and sequential logic programming. Designed for ACSE (Autonomous, Connected, Software, and Engineering) students, this report provides a comprehensive understanding of how PLCs orchestrate multiple hardware components to achieve automated material handling in manufacturing environments. The conveyor system employs proximity sensors for object detection, motors for belt propulsion, and a structured ladder logic program for sequential operations including object counting, sorting, and emergency stop functions. This practical application illustrates core principles of industrial automation that form the foundation of modern smart manufacturing systems."));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 3: Table of Contents
body.Append(CreateHeading1("Table of Contents"));
body.Append(CreateTocSection());
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 4: Introduction
body.Append(CreateHeading1("1. Introduction"));
body.Append(CreateHeading2("1.1 Background on Industrial Automation"));
body.Append(CreateParagraph("Industrial automation represents the cornerstone of modern manufacturing, enabling organizations to achieve unprecedented levels of productivity, consistency, and efficiency. The integration of automated systems in production facilities has revolutionized how goods are manufactured, processed, and distributed across global supply chains. At its core, industrial automation involves the use of control systems such as PLCs, computers, and robotics to operate various production machinery and processes, thereby reducing the need for human intervention in repetitive and potentially hazardous tasks."));
body.Append(CreateParagraph("The evolution of automation technology spans from early mechanical systems and pneumatic controls to today's sophisticated computer-based control networks. Modern automation architectures incorporate multiple layers of control, from field-level sensors and actuators through supervisory control systems to enterprise-level manufacturing execution systems. This hierarchical structure enables real-time monitoring and control while maintaining the flexibility required in dynamic production environments.");
body.Append(CreateHeading2("1.2 Objectives"));
body.Append(CreateParagraph("This case study aims to achieve the following educational objectives:"));
body.Append(CreateBulletParagraph("Understand the fundamental principles of industrial automation systems"));
body.Append(CreateBulletParagraph("Analyze the role and functionality of Programmable Logic Controllers (PLCs) in automated control"));
body.Append(CreateBulletParagraph("Examine the integration of sensors and actuators in a conveyor belt system"));
body.Append(CreateBulletParagraph("Develop skills in reading and interpreting ladder logic diagrams"));
body.Append(CreateBulletParagraph("Evaluate the advantages and limitations of automated conveyor systems"));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 5: Literature Review / Theory
body.Append(CreateHeading1("2. Literature Review and Theory"));
body.Append(CreateHeading2("2.1 Industrial Automation Concepts"));
body.Append(CreateParagraph("Industrial automation encompasses the use of control systems and information technologies to handle different processes and machinery in an industry, reducing manual interventions and enhancing system performance. The key components of any automated system include:"));
body.Append(CreateBulletParagraph("Controllers: The brain of the automation system that executes control logic"));
body.Append(CreateBulletParagraph("Sensors: Devices that detect physical parameters and convert them to electrical signals"));
body.Append(CreateBulletParagraph("Actuators: Components that execute control commands to affect the physical world"));
body.Append(CreateBulletParagraph("Human-Machine Interfaces (HMI): Allow operators to monitor and interact with the system"));
body.Append(CreateHeading2("2.2 Programmable Logic Controllers (PLC)"));
body.Append(CreateParagraph("A Programmable Logic Controller (PLC) is a specialized industrial computer designed for real-time control of manufacturing processes. Unlike general-purpose computers, PLCs are engineered to operate in harsh industrial environments with temperature extremes, electrical noise, and mechanical vibration."));
body.Append(CreateParagraph("The fundamental characteristics of PLCs include:"));
body.Append(CreateBulletParagraph("Rugged design suitable for industrial environments"));
body.Append(CreateBulletParagraph("Real-time operation with deterministic response times"));
body.Append(CreateBulletParagraph("Modular architecture for flexible I/O configuration"));
body.Append(CreateBulletParagraph("Programming languages including Ladder Logic, Function Block, and Structured Text"));
body.Append(CreateHeading2("2.3 Sensors in Automation"));
body.Append(CreateParagraph("Sensors serve as the eyes and ears of automated systems, converting physical phenomena into electrical signals that controllers can process. Common sensors used in conveyor systems include:"));
body.Append(CreateBulletParagraph("Proximity Sensors: Detect the presence or absence of objects without physical contact"));
body.Append(CreateBulletParagraph("Photoelectric Sensors: Use light beams to detect objects across defined sensing distances"));
body.Append(CreateBulletParagraph("Limit Switches: Mechanical devices that produce signals when actuated by physical contact"));
body.Append(CreateBulletParagraph("Encoders: Provide position and speed feedback for motor control applications"));
body.Append(CreateHeading2("2.4 Actuators"));
body.Append(CreateParagraph("Actuators are the muscles of automated systems, converting control signals into physical actions. In conveyor systems, the primary actuators include:"));
body.Append(CreateBulletParagraph("Electric Motors: Drive the conveyor belt at controlled speeds"));
body.Append(CreateBulletParagraph("Pneumatic Cylinders: Provide linear motion for sorting gates and pushers"));
body.Append(CreateBulletParagraph("Solenoids: Control valve positions in hydraulic and pneumatic systems"));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 6: System Architecture
body.Append(CreateHeading1("3. System Architecture"));
body.Append(CreateParagraph("The automated conveyor belt system comprises several integrated components that work together to achieve material handling objectives. The system architecture can be organized into three primary layers:"));
body.Append(CreateHeading2("3.1 Physical Layer (Hardware Components)"));
body.Append(CreateParagraph("The physical layer consists of all tangible equipment that forms the conveyor system:"));
body.Append(CreateBulletParagraph("Conveyor Belt: A continuous loop of material handling surface powered by an electric motor"));
body.Append(CreateBulletParagraph("Drive Motor: 3-phase induction motor providing rotational force to drive pulley"));
body.Append(CreateBulletParagraph("PLC Controller: Siemens S7-1200 or equivalent industrial controller"));
body.Append(CreateBulletParagraph("Sensor Array: Proximity and photoelectric sensors for object detection and positioning"));
body.Append(CreateBulletParagraph("Control Panel: Housing PLC, power supplies, and operator interface components"));
body.Append(CreateHeading2("3.2 Control Layer"));
body.Append(CreateParagraph("The control layer implements the decision-making logic that governs system behavior:"));
body.Append(CreateBulletParagraph("PLC Program: Ladder logic instructions defining operational sequences"));
body.Append(CreateBulletParagraph("I/O Mapping: Configuration of input and output addresses for sensors and actuators"));
body.Append(CreateBulletParagraph("Communication: Ethernet/IP or Profinet links for HMI connectivity"));
body.Append(CreateHeading2("3.3 Interface Layer"));
body.Append(CreateParagraph("The interface layer enables human interaction and system monitoring:"));
body.Append(CreateBulletParagraph("HMI Panel: Touch screen display for status indication and manual control"));
body.Append(CreateBulletParagraph("Indicator Lights: Visual feedback for system state and alarm conditions"));
body.Append(CreateBulletParagraph("Emergency Stop: Hardware-level safety intervention capability"));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 7: Working Principle
body.Append(CreateHeading1("4. Working Principle"));
body.Append(CreateParagraph("The automated conveyor belt system operates through a coordinated sequence of events controlled by the PLC program. The working principle can be described in the following operational phases:"));
body.Append(CreateHeading2("4.1 System Start-Up"));
body.Append(CreateParagraph("When the system is energized, the PLC executes initialization routines that verify all components are operational. The start-up sequence includes:"));
body.Append(CreateNumberedParagraph("PLC performs self-diagnostic checks on input and output modules"));
body.Append(CreateNumberedParagraph("All outputs are set to safe default states (conveyor stopped)"));
body.Append(CreateNumberedParagraph("HMI displays ready status and awaits operator command"));
body.Append(CreateNumberedParagraph("Proximity sensors confirm belt position at home reference"));
body.Append(CreateHeading2("4.2 Normal Operating Mode"));
body.Append(CreateParagraph("During normal operation, the conveyor system follows this repetitive sequence:"));
body.Append(CreateNumberedParagraph("Object detection sensor monitors incoming items on the conveyor"));
body.Append(CreateNumberedParagraph("When object is detected, counter increments and timer starts"));
body.Append(CreateNumberedParagraph("Object travels along conveyor to the sorting station"));
body.Append(CreateNumberedParagraph("Secondary sensor confirms object arrival at sorting position"));
body.Append(CreateNumberedParagraph("Sorting actuator activates based on object type (determined by sensor pattern)"));
body.Append(CreateNumberedParagraph("Object is diverted to appropriate collection bin"));
body.Append(CreateNumberedParagraph("Process repeats for subsequent objects"));
body.Append(CreateHeading2("4.3 Emergency Stop Condition"));
body.Append(CreateParagraph("When an emergency stop is triggered, the PLC immediately de-energizes all outputs, stopping the conveyor motor and retracting any pneumatic actuators to safe positions. The emergency stop condition can be activated by:"));
body.Append(CreateBulletParagraph("Manual emergency stop button pressed by operator"));
body.Append(CreateBulletParagraph("Conveyor belt misalignment detected by safety switch"));
body.Append(CreateBulletParagraph("PLC detecting motor overload condition"));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 8: Components Description
body.Append(CreateHeading1("5. Components Description"));
body.Append(CreateHeading2("5.1 PLC (Programmable Logic Controller)"));
body.Append(CreateParagraph("The PLC serves as the central control unit of the conveyor system. A typical specification includes:"));
body.Append(CreateBulletParagraph("Processor: 32-bit CPU with scan times less than 1ms per 1000 instructions"));
body.Append(CreateBulletParagraph("Memory: 100KB work memory, 4MB load memory for program storage"));
body.Append(CreateBulletParagraph("Digital Inputs: 16 x 24V DC inputs for sensor connections"));
body.Append(CreateBulletParagraph("Digital Outputs: 12 x 24V DC outputs for actuator control"));
body.Append(CreateBulletParagraph("Communication: Ethernet port for programming and HMI interface"));
body.Append(CreateHeading2("5.2 Conveyor Belt Assembly"));
body.Append(CreateParagraph("The conveyor belt assembly consists of:"));
body.Append(CreateBulletParagraph("Belt: PVC or rubber material, 500mm width, endless loop construction"));
body.Append(CreateBulletParagraph("Drive Pulley: 200mm diameter, crowned surface for belt tracking"));
body.Append(CreateBulletParagraph("Idler Pulleys: Support the return belt and maintain tension"));
body.Append(CreateBulletParagraph("Frame: Aluminum extrusion or steel channel structure"));
body.Append(CreateHeading2("5.3 Sensors"));
body.Append(CreateParagraph("Object Detection Sensor (Photoelectric):"));
body.Append(CreateBulletParagraph("Type: Diffuse reflective photoelectric sensor"));
body.Append(CreateBulletParagraph("Sensing Range: 100mm to 800mm adjustable"));
body.Append(CreateBulletParagraph("Response Time: Less than 1ms"));
body.Append(CreateBulletParagraph("Output: PNP transistor, 24V DC"));
body.Append(CreateParagraph("Position Reference Sensor (Proximity):"));
body.Append(CreateBulletParagraph("Type: Inductive proximity sensor"));
body.Append(CreateBulletParagraph("Sensing Distance: 8mm flush mount"));
body.Append(CreateBulletParagraph("Housing: M18 threaded cylindrical"));
body.Append(CreateBulletParagraph("Output: PNP normally open"));
body.Append(CreateHeading2("5.4 Drive Motor"));
body.Append(CreateParagraph("The drive motor specifications:"));
body.Append(CreateBulletParagraph("Type: 3-phase squirrel cage induction motor"));
body.Append(CreateBulletParagraph("Power Rating: 1.5 kW (2 HP)"));
body.Append(CreateBulletParagraph("Speed: 1420 RPM at 50Hz"));
body.Append(CreateBulletParagraph("Voltage: 400V AC, 50Hz"));
body.Append(CreateBulletParagraph("Motor Starter: Direct-on-line with overload protection"));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 9: Control Logic / Flowchart
body.Append(CreateHeading1("6. Control Logic and Flowchart"));
body.Append(CreateHeading2("6.1 Ladder Logic Overview"));
body.Append(CreateParagraph("Ladder Logic is the predominant programming language for PLCs in industrial automation due to its visual representation of electrical relay circuits. The ladder logic for the conveyor system implements the following control functions:"));
body.Append(CreateHeading2("6.2 Control Logic Description"));
body.Append(CreateParagraph("The control logic is organized into the following program segments:"));
body.Append(CreateParagraph("Segment 1 - System Start/Stop:"));
body.Append(CreateBulletParagraph("Start pushbutton (I0.0) activates the system enable bit (M0.0)"));
body.Append(CreateBulletParagraph("Stop pushbutton (I0.1) resets the system enable bit"));
body.Append(CreateBulletParagraph("Emergency stop (I0.2) triggers immediate shutdown sequence"));
body.Append(CreateParagraph("Segment 2 - Conveyor Control:"));
body.Append(CreateBulletParagraph("Conveyor motor output (Q0.0) enabled when system running and no fault"));
body.Append(CreateBulletParagraph("Motor overload feedback (I0.3) triggers fault shutdown"));
body.Append(CreateParagraph("Segment 3 - Object Detection and Counting:"));
body.Append(CreateBulletParagraph("Detection sensor (I0.4) increments counter on rising edge"));
body.Append(CreateBulletParagraph("Count value stored in counter preset for batch quantity"));
body.Append(CreateParagraph("Segment 4 - Sorting Control:"));
body.Append(CreateBulletParagraph("Sorting solenoid output (Q0.1) pulsed for fixed duration"));
body.Append(CreateBulletParagraph("Timer (TON) ensures proper sorting cycle completion"));
body.Append(CreateHeading2("6.3 Sequential Function Chart"));
body.Append(CreateParagraph("The system operation follows a defined state sequence:"));
body.Append(CreateBulletParagraph("Step 1: IDLE - System waiting for start command"));
body.Append(CreateBulletParagraph("Step 2: RUNNING - Conveyor operational, monitoring for objects"));
body.Append(CreateBulletParagraph("Step 3: DETECT - Object detected, increment counter"));
body.Append(CreateBulletParagraph("Step 4: SORT - Activate sorting mechanism"));
body.Append(CreateBulletParagraph("Step 5: RETURN - Complete sorting action, return to RUNNING"));
body.Append(CreateHeading2("6.4 Flowchart Description"));
body.Append(CreateParagraph("The flowchart illustrates the decision-making process in the PLC program. Starting from system initialization, the program continuously monitors the start signal. When activated, the conveyor motor engages. The program then enters a continuous monitoring loop, checking for object detection signals. Upon detection, the system determines sorting requirements and activates the appropriate sorting mechanism. The process continues until a stop signal is received or an emergency condition is detected, at which point the system enters a safe shutdown sequence."));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 10: Advantages and Applications
body.Append(CreateHeading1("7. Advantages and Applications"));
body.Append(CreateHeading2("7.1 Advantages of Automated Conveyor Systems"));
body.Append(CreateParagraph("Automated conveyor belt systems with PLC control offer numerous benefits:"));
body.Append(CreateBulletParagraph("Increased Productivity: Continuous operation without fatigue-related slowdowns"));
body.Append(CreateBulletParagraph("Consistent Quality: Uniform handling ensures product quality consistency"));
body.Append(CreateBulletParagraph("Labor Cost Reduction: Reduced manual material handling requirements"));
body.Append(CreateBulletParagraph("Flexibility: Easy reprogramming adapts system to different products"));
body.Append(CreateBulletParagraph("Safety: Reduced human exposure to hazardous working conditions"));
body.Append(CreateBulletParagraph("Integration: Seamlessly connects with other automated equipment"));
body.Append(CreateBulletParagraph("Data Collection: Built-in sensors enable production monitoring and analytics"));
body.Append(CreateHeading2("7.2 Industrial Applications"));
body.Append(CreateParagraph("Conveyor systems with PLC control find application across numerous industries:"));
body.Append(CreateBulletParagraph("Automotive Manufacturing: Assembly line component transport and sorting"));
body.Append(CreateBulletParagraph("Food and Beverage: Processing, packaging, and labeling operations"));
body.Append(CreateBulletParagraph("Pharmaceuticals: Cleanroom material handling and inspection"));
body.Append(CreateBulletParagraph("E-commerce Logistics: Warehouse picking, sorting, and shipping operations"));
body.Append(CreateBulletParagraph("Electronics Assembly: PCB handling and component placement"));
body.Append(CreateBulletParagraph("Mining and Aggregates: Raw material transport and processing"));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 11: Limitations
body.Append(CreateHeading1("8. Limitations"));
body.Append(CreateParagraph("Despite their advantages, automated conveyor systems have certain limitations that must be considered during system design and implementation:"));
body.Append(CreateHeading2("8.1 Technical Limitations"));
body.Append(CreateBulletParagraph("Fixed Routing: Products can only travel along predetermined conveyor paths"));
body.Append(CreateBulletParagraph("Speed Constraints: Maximum belt speed limited by product stability requirements"));
body.Append(CreateBulletParagraph("Size Limitations: Products must fit within conveyor width and clearance specifications"));
body.Append(CreateBulletParagraph("Single Point of Failure: Conveyor breakdown halts entire production line without buffering"));
body.Append(CreateBulletParagraph("Initial Investment: Significant capital cost for equipment, installation, and programming"));
body.Append(CreateHeading2("8.2 Operational Limitations"));
body.Append(CreateBulletParagraph("Maintenance Requirements: Regular maintenance needed for belts, motors, and sensors"));
body.Append(CreateBulletParagraph("Environmental Sensitivity: Performance affected by dust, moisture, and temperature"));
body.Append(CreateBulletParagraph("Product Damage Risk: Delicate items may be damaged during conveyor transport"));
body.Append(CreateBulletParagraph("Changeover Time: Product changeovers may require mechanical adjustments"));
body.Append(CreateHeading2("8.3 Economic Considerations"));
body.Append(CreateBulletParagraph("The economic viability of conveyor automation depends on:"));
body.Append(CreateBulletParagraph("Production Volume: High volumes necessary to justify automation investment"));
body.Append(CreateBulletParagraph("Labor Costs: Cost-benefit more favorable in high-wage regions"));
body.Append(CreateBulletParagraph("Downtime Costs: Production loss during maintenance or failures"));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 12: Conclusion
body.Append(CreateHeading1("9. Conclusion"));
body.Append(CreateParagraph("This case study has presented a comprehensive examination of an automated conveyor belt system with PLC control, demonstrating fundamental principles of industrial automation relevant to ACSE students. The analysis has revealed several key insights:"));
body.Append(CreateParagraph("The integration of PLCs with sensors and actuators creates powerful automated systems capable of executing complex material handling sequences with precision and reliability. The ladder logic programming approach provides an accessible method for implementing sequential control algorithms, making PLC-based automation an ideal learning platform for engineering students."));
body.Append(CreateParagraph("The conveyor system architecture demonstrates how modular components can be integrated to achieve flexible automation solutions. The separation of physical, control, and interface layers facilitates system troubleshooting and modification, essential skills for automation professionals."));
body.Append(CreateParagraph("While automated conveyor systems offer substantial benefits in productivity and consistency, practical considerations including initial investment, maintenance requirements, and operational limitations must guide implementation decisions. Understanding these trade-offs prepares students to make informed engineering judgments in their careers."));
body.Append(CreateParagraph("The knowledge gained from this case study provides a foundation for exploring more advanced automation topics including robotics integration, distributed control systems, and Industry 4.0 concepts. As manufacturing continues to evolve toward smart factories with connected systems, the fundamental principles demonstrated in this simple conveyor system remain essential building blocks for complex automation solutions."));
body.Append(new Paragraph(new Run(new Break { Type = BreakValues.Page })));

// Section 13: References
body.Append(CreateHeading1("10. References"));
body.Append(CreateReference("1. Bolton, W. (2015). Programmable Logic Controllers. Newnes.");
body.Append(CreateReference("2. Petruzela, L. (2019). Industrial Automation. Goodheart-Willcox.");
body.Append(CreateReference("3. Siemens AG. (2020). SIMATIC S7-1200 System Manual. Siemens.");
body.Append(CreateReference("4. Hughes, T. (2017). Programmable Logic Controllers. Academic Press.");
body.Append(CreateReference("5. Laplante, P. (2018). Real-Time Systems Design and Analysis. Wiley.");
body.Append(CreateReference("6. Rajput, R.K. (2016). Industrial Automation and Robotics. S. Chand Publishing.");
body.Append(CreateReference("7. Stenerson, J. (2018). Fundamentals of Programmable Logic Controllers, Sensors, and Communications. Pearson.");

// Add section properties at the end (for last section)
var sectPr = new SectionProperties(
    new PageSize { Width = PAGE_WIDTH, Height = PAGE_HEIGHT },
    new PageMargin { Top = MARGIN, Right = MARGIN, Bottom = MARGIN, Left = MARGIN, Header = 720, Footer = 720 }
);

// Add page numbers in footer
var footerPart = mainPart.AddNewPart<FooterPart>();
footerPart.Footer = new Footer(
    new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = "20" })),
        new Text("Page ") { Space = SpaceProcessingModeValues.Preserve }),
    new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = "20" })),
        new FieldChar { FieldCharType = FieldCharValues.Begin }),
    new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = "20" })),
        new FieldCode { Text = " PAGE " }),
    new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = "20" })),
        new FieldChar { FieldCharType = FieldCharValues.Separate }),
    new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = "20" })),
        new Text("1")),
    new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = "20" })),
        new FieldChar { FieldCharType = FieldCharValues.End })
    );
footerPart.Footer.Save();

var footerRefId = mainPart.GetIdOfPart(footerPart);
sectPr.Append(new FooterReference { Type = HeaderFooterValues.Default, Id = footerRefId });

body.Append(sectPr);

mainPart.Document = new Document(body);
mainPart.Document.Save();

Console.WriteLine($"Document created successfully: {outputPath}");

// ─────────────────────────────────────────────────────────────────
// Helper Methods
// ─────────────────────────────────────────────────────────────────

SdtBlock CreateTocSection()
{
    var sdtBlock = new SdtBlock();

    var sdtPr = new SdtProperties();
    sdtPr.Append(new SdtContentDocPartObject(
        new DocPartGallery { Val = "Table of Contents" },
        new DocPartUnique()));
    sdtBlock.Append(sdtPr);

    var sdtContent = new SdtContentBlock();

    // TOC field paragraph
    var fieldPara = new Paragraph();
    fieldPara.Append(new Run(
        new FieldChar { FieldCharType = FieldCharValues.Begin }));
    fieldPara.Append(new Run(
        new FieldCode { Text = " TOC \\o \"1-3\" \\h \\z \\u " }));
    fieldPara.Append(new Run(
        new FieldChar { FieldCharType = FieldCharValues.Separate }));
    fieldPara.Append(new Run(
        new Text("Update this table of contents in Word") { Space = SpaceProcessingModeValues.Preserve }));
    fieldPara.Append(new Run(
        new FieldChar { FieldCharType = FieldCharValues.End }));
    sdtContent.Append(fieldPara);

    sdtBlock.Append(sdtContent);
    return sdtBlock;
}

Paragraph CreateCoverPage()
{
    var coverElements = new List<Paragraph>();

    // Add vertical spacing
    for (int i = 0; i < 5; i++)
        coverElements.Add(new Paragraph());

    // Title
    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "400", After = "200", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new Bold(),
                new FontSize { Val = "36" }),
            new Text("CASE STUDY REPORT"))));

    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "200", After = "400", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new Bold(),
                new FontSize { Val = "32" }),
            new Text("Automated Conveyor Belt System"))));

    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "200", After = "600", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = "28" }),
            new Text("with PLC Control"))));

    // Add spacing
    for (int i = 0; i < 6; i++)
        coverElements.Add(new Paragraph());

    // Course info
    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "200", After = "100", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text("Course: Multidisciplinary Minor V - Industrial Automation & Control"))));

    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "100", After = "100", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text("Course Code: RAMD 302"))));

    // Add spacing
    for (int i = 0; i < 4; i++)
        coverElements.Add(new Paragraph());

    // Student details
    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "200", After = "100", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text("Submitted By:"))));

    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "100", After = "100", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new Bold(),
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text("Avdhoot Chakradeo"))));

    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "100", After = "100", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text("Roll Number: 2317034"))));

    // Add spacing
    for (int i = 0; i < 2; i++)
        coverElements.Add(new Paragraph());

    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "200", After = "100", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text("Rajarambapu Institute of Technology"))));

    // Add spacing
    for (int i = 0; i < 2; i++)
        coverElements.Add(new Paragraph());

    coverElements.Add(new Paragraph(
        new ParagraphProperties(
            new Justification { Val = JustificationValues.Center },
            new SpacingBetweenLines { Before = "200", After = "0", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = "22" }),
            new Text("Academic Year: 2025-26"))));

    var result = new Paragraph();
    return result;
}

Paragraph CreateHeading1(string text)
{
    return new Paragraph(
        new ParagraphProperties(
            new ParagraphStyleId { Val = "Heading1" },
            new SpacingBetweenLines { Before = "480", After = "200", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new KeepNext(),
            new KeepLines()),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new Bold(),
                new FontSize { Val = HEADING1_SIZE.ToString() }),
            new Text(text)));
}

Paragraph CreateHeading2(string text)
{
    return new Paragraph(
        new ParagraphProperties(
            new ParagraphStyleId { Val = "Heading2" },
            new SpacingBetweenLines { Before = "360", After = "160", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new KeepNext(),
            new KeepLines()),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new Bold(),
                new FontSize { Val = HEADING2_SIZE.ToString() }),
            new Text(text)));
}

Paragraph CreateHeading3(string text)
{
    return new Paragraph(
        new ParagraphProperties(
            new ParagraphStyleId { Val = "Heading3" },
            new SpacingBetweenLines { Before = "240", After = "120", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new KeepNext()),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new Bold(),
                new FontSize { Val = HEADING3_SIZE.ToString() }),
            new Text(text)));
}

Paragraph CreateParagraph(string text)
{
    return new Paragraph(
        new ParagraphProperties(
            new SpacingBetweenLines { Before = "0", After = "200", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new Justification { Val = JustificationValues.Both }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text(text)));
}

Paragraph CreateBulletParagraph(string text)
{
    return new Paragraph(
        new ParagraphProperties(
            new SpacingBetweenLines { Before = "0", After = "120", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new Indentation { Left = "720", Hanging = "360" }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text("\u2022  " + text)));
}

Paragraph CreateNumberedParagraph(string text)
{
    return new Paragraph(
        new ParagraphProperties(
            new SpacingBetweenLines { Before = "0", After = "120", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new Indentation { Left = "720", Hanging = "360" }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text(text)));
}

Paragraph CreateReference(string text)
{
    return new Paragraph(
        new ParagraphProperties(
            new SpacingBetweenLines { Before = "0", After = "120", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new Indentation { Left = "720", Hanging = "360" }),
        new Run(
            new RunProperties(
                new RunFonts { Ascii = FONT_NAME, HighAnsi = FONT_NAME },
                new FontSize { Val = BODY_FONT_SIZE.ToString() }),
            new Text(text)));
}

void CreateAcademicStyles(Styles styles)
{
    // Normal style
    styles.Append(new Style(
        new StyleName { Val = "Normal" },
        new UIPriority { Val = 0 },
        new PrimaryStyle(),
        new StyleParagraphProperties(
            new SpacingBetweenLines
            {
                After = "200",
                Line = LINE_SPACING,
                LineRule = LineSpacingRuleValues.Auto
            },
            new Justification { Val = JustificationValues.Both }),
        new StyleRunProperties(
            new RunFonts
            {
                Ascii = FONT_NAME,
                HighAnsi = FONT_NAME,
                EastAsia = "SimSun",
                ComplexScript = FONT_NAME
            },
            new FontSize { Val = BODY_FONT_SIZE.ToString() },
            new FontSizeComplexScript { Val = BODY_FONT_SIZE.ToString() }
        )
    )
    {
        Type = StyleValues.Paragraph,
        StyleId = "Normal",
        Default = true
    });

    // Heading 1
    styles.Append(new Style(
        new StyleName { Val = "heading 1" },
        new BasedOn { Val = "Normal" },
        new NextParagraphStyle { Val = "Normal" },
        new UIPriority { Val = 9 },
        new PrimaryStyle(),
        new StyleParagraphProperties(
            new KeepNext(),
            new KeepLines(),
            new SpacingBetweenLines { Before = "480", After = "200", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new OutlineLevel { Val = 0 }),
        new StyleRunProperties(
            new RunFonts
            {
                Ascii = FONT_NAME,
                HighAnsi = FONT_NAME
            },
            new Bold(),
            new FontSize { Val = HEADING1_SIZE.ToString() },
            new FontSizeComplexScript { Val = HEADING1_SIZE.ToString() }
        )
    )
    {
        Type = StyleValues.Paragraph,
        StyleId = "Heading1"
    });

    // Heading 2
    styles.Append(new Style(
        new StyleName { Val = "heading 2" },
        new BasedOn { Val = "Normal" },
        new NextParagraphStyle { Val = "Normal" },
        new UIPriority { Val = 9 },
        new PrimaryStyle(),
        new StyleParagraphProperties(
            new KeepNext(),
            new KeepLines(),
            new SpacingBetweenLines { Before = "360", After = "160", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new OutlineLevel { Val = 1 }),
        new StyleRunProperties(
            new RunFonts
            {
                Ascii = FONT_NAME,
                HighAnsi = FONT_NAME
            },
            new Bold(),
            new FontSize { Val = HEADING2_SIZE.ToString() },
            new FontSizeComplexScript { Val = HEADING2_SIZE.ToString() }
        )
    )
    {
        Type = StyleValues.Paragraph,
        StyleId = "Heading2"
    });

    // Heading 3
    styles.Append(new Style(
        new StyleName { Val = "heading 3" },
        new BasedOn { Val = "Normal" },
        new NextParagraphStyle { Val = "Normal" },
        new UIPriority { Val = 9 },
        new PrimaryStyle(),
        new StyleParagraphProperties(
            new KeepNext(),
            new SpacingBetweenLines { Before = "240", After = "120", Line = LINE_SPACING, LineRule = LineSpacingRuleValues.Auto },
            new OutlineLevel { Val = 2 }),
        new StyleRunProperties(
            new RunFonts
            {
                Ascii = FONT_NAME,
                HighAnsi = FONT_NAME
            },
            new Bold(),
            new FontSize { Val = HEADING3_SIZE.ToString() },
            new FontSizeComplexScript { Val = HEADING3_SIZE.ToString() }
        )
    )
    {
        Type = StyleValues.Paragraph,
        StyleId = "Heading3"
    });

    // TOC Heading
    styles.Append(new Style(
        new StyleName { Val = "TOC Heading" },
        new BasedOn { Val = "Heading1" },
        new UIPriority { Val = 9 },
        new PrimaryStyle(),
        new StyleParagraphProperties(
            new KeepNext(),
            new KeepLines(),
            new SpacingBetweenLines { Before = "240", After = "120" }),
        new StyleRunProperties(
            new RunFonts
            {
                Ascii = FONT_NAME,
                HighAnsi = FONT_NAME
            },
            new Bold(),
            new FontSize { Val = HEADING1_SIZE.ToString() },
            new FontSizeComplexScript { Val = HEADING1_SIZE.ToString() }
        )
    )
    {
        Type = StyleValues.Paragraph,
        StyleId = "TOCHeading"
    });
}