# XML Decryption Utility

## Overview

This utility decrypts XML content based on a dictionary/mapping embedded within the XML file itself. It's useful for scenarios where XML data contains encrypted or encoded values that need to be replaced with their actual values according to a predefined mapping.

## Features

- Extract a decryption dictionary from XML structure
- Decrypt text content in elements
- Decrypt attribute values
- Preserve the original XML structure
- Support for recursive element processing

## Installation

No special installation required. The utility uses only Python standard library modules:
- `xml.etree.ElementTree` for XML parsing
- `argparse` for command-line argument parsing
- `sys` for system operations

## Usage

### Command Line

```bash
python tools/xml_decrypt.py <input_xml_file> [output_xml_file] [--print]
```

#### Arguments

- `input_file`: Path to the input XML file containing encrypted content and the dictionary
- `output_file` (optional): Path where the decrypted XML should be saved
- `--print`: Print the decrypted XML to stdout

#### Examples

1. **Decrypt and print to stdout:**
   ```bash
   python tools/xml_decrypt.py tools/example_encrypted.xml --print
   ```

2. **Decrypt and save to a file:**
   ```bash
   python tools/xml_decrypt.py tools/example_encrypted.xml output.xml
   ```

3. **Decrypt, save, and print:**
   ```bash
   python tools/xml_decrypt.py tools/example_encrypted.xml output.xml --print
   ```

### XML Format

The input XML file should follow this structure:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<root>
    <dictionary>
        <!-- Mapping of encrypted values to decrypted values -->
        <entry encrypted="enc_001" decrypted="Python" />
        <entry encrypted="enc_002" decrypted="WebAssembly" />
        <entry encrypted="enc_003" decrypted="JavaScript" />
    </dictionary>
    
    <data>
        <message>enc_001 is great!</message>
        <item name="enc_002">Uses enc_003</item>
    </data>
</root>
```

After decryption, the output will be:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<root>
    <dictionary>
        <entry encrypted="enc_001" decrypted="Python" />
        <entry encrypted="enc_002" decrypted="WebAssembly" />
        <entry encrypted="enc_003" decrypted="JavaScript" />
    </dictionary>
    
    <data>
        <message>Python is great!</message>
        <item name="WebAssembly">Uses JavaScript</item>
    </data>
</root>
```

### Key Points

1. **Dictionary Element**: The `<dictionary>` element contains the mapping
2. **Entry Elements**: Each `<entry>` has `encrypted` and `decrypted` attributes
3. **Preservation**: The dictionary element is preserved in the output
4. **Recursive**: All elements and their children are processed
5. **Attributes**: Both text content and attribute values are decrypted

## Python API

You can also use the utility as a Python module:

```python
from tools.xml_decrypt import decrypt_xml, extract_dictionary

# Decrypt an XML file
decrypted_xml = decrypt_xml('input.xml', 'output.xml')

# Or use individual functions
import xml.etree.ElementTree as ET
from tools.xml_decrypt import extract_dictionary, decrypt_element

tree = ET.parse('input.xml')
root = tree.getroot()
dictionary = extract_dictionary(root)

for element in root:
    if element.tag != 'dictionary':
        decrypt_element(element, dictionary)
```

## Testing

Run the unit tests with:

```bash
python -m unittest test.test_xml_decrypt -v
```

All tests should pass, covering:
- Dictionary extraction
- Text decryption
- Element decryption (including recursive)
- Full XML file decryption
- Edge cases (empty dictionaries, None values, etc.)

## Example Files

- `tools/example_encrypted.xml`: Sample encrypted XML file with dictionary
- Run decryption: `python tools/xml_decrypt.py tools/example_encrypted.xml --print`

## Error Handling

The utility handles various error scenarios:
- Missing input file
- Invalid XML format
- Missing dictionary (warning issued, no decryption performed)
- Invalid dictionary entries (skipped)

## Use Cases

1. **Configuration Files**: Store encrypted configuration values with a key mapping
2. **Data Obfuscation**: Simple obfuscation of XML data with a translation map
3. **Template Processing**: Replace placeholders with actual values
4. **Internationalization**: Map coded values to localized strings

## Limitations

- Simple string replacement (not true encryption)
- Dictionary must be embedded in the XML
- No support for complex encryption algorithms
- All decryption happens in memory

## Contributing

When extending this utility:
1. Add tests for new functionality
2. Maintain backwards compatibility
3. Update this README with new features
4. Follow the existing code style

## License

This utility is part of the Pyodide project and follows its licensing terms.
