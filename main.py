import os

# ----- CONFIG -----
ID_FILE = r"C:\my_files\DEV\createXML\Identifiers.txt"         # Text file with identifiers (one per line)
OUTPUT_DIR = r"C:\my_files\DEV\createXML\Identifiers"             # Folder to save generated XMLs
XML_TEMPLATE = """
<?xml version="1.0" encoding="utf-8" standalone="yes"?>
<root>
  <header eventId="0" eventName="partReceived" version="1.0" eventSwitch="1000" contentType="3">
    <location lineNo="3" statNo="10" statIdx="1" fuNo="1" workPos="1" toolPos="1" application="PLC" processName="TMC_BodyControl" processNo="10" />
  </header>
  <event>
    <partReceived identifier="{IDENTIFIER}" typeVar="" typeNo="" typeVersion="" />
  </event>
  <body>
    <items>
      <item name="routeListName" value="TMC8_Machining" dataType="8" />
    </items>
    <structs>
      <workPart nextProcessNo="4" />
    </structs>
  </body>
</root>
"""  # Or load from external file if needed
# -------------------

# Create output folder if missing
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Read all identifiers
with open(ID_FILE, "r") as file:
    identifiers = [line.strip() for line in file if line.strip()]

# Generate XML files
for ident in identifiers:
    xml_content = XML_TEMPLATE.replace("{IDENTIFIER}", ident)

    output_file = os.path.join(OUTPUT_DIR, f"{ident}.xml")

    with open(output_file, "w", encoding="utf-8") as xml_file:
        xml_file.write(xml_content)

    print(f"Generated: {output_file}")

print("✔ All XML files generated successfully!")
