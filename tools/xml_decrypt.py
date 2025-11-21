#!/usr/bin/env python3
"""
XML Decryption Utility

This utility decrypts XML content based on a dictionary/mapping embedded within the XML itself.
The dictionary maps encrypted keys to their decrypted values.

Usage:
    python xml_decrypt.py <input_xml_file> [output_xml_file]

XML Format:
    The XML should contain a <dictionary> element with <entry> elements that define the mapping:
    <root>
        <dictionary>
            <entry encrypted="abc" decrypted="hello" />
            <entry encrypted="xyz" decrypted="world" />
        </dictionary>
        <data>
            <item>abc xyz</item>
        </data>
    </root>

    After decryption, the <data> section will have encrypted values replaced with decrypted ones.
"""

import xml.etree.ElementTree as ET
import sys
import argparse


def extract_dictionary(root):
    """
    Extract the decryption dictionary from the XML.
    
    Args:
        root: The root element of the XML tree
        
    Returns:
        dict: A dictionary mapping encrypted values to decrypted values
    """
    dictionary = {}
    dict_element = root.find('dictionary')
    
    if dict_element is None:
        return dictionary
    
    for entry in dict_element.findall('entry'):
        encrypted = entry.get('encrypted')
        decrypted = entry.get('decrypted')
        if encrypted and decrypted:
            dictionary[encrypted] = decrypted
    
    return dictionary


def decrypt_text(text, dictionary):
    """
    Decrypt text by replacing encrypted values with decrypted ones.
    
    Uses a single-pass replacement to avoid double-replacement issues.
    Keys are sorted by length (longest first) to handle overlapping patterns.
    
    Args:
        text: The text to decrypt
        dictionary: The decryption dictionary
        
    Returns:
        str: The decrypted text
    """
    if text is None:
        return None
    
    if not dictionary:
        return text
    
    # Sort keys by length (longest first) to handle overlapping patterns correctly
    sorted_keys = sorted(dictionary.keys(), key=len, reverse=True)
    
    decrypted_text = text
    for encrypted in sorted_keys:
        decrypted_text = decrypted_text.replace(encrypted, dictionary[encrypted])
    
    return decrypted_text


def decrypt_element(element, dictionary):
    """
    Recursively decrypt an XML element and its children.
    
    Args:
        element: The XML element to decrypt
        dictionary: The decryption dictionary
    """
    # Decrypt text content
    if element.text:
        element.text = decrypt_text(element.text, dictionary)
    
    # Decrypt tail text
    if element.tail:
        element.tail = decrypt_text(element.tail, dictionary)
    
    # Decrypt attributes
    for attr_name, attr_value in element.attrib.items():
        element.attrib[attr_name] = decrypt_text(attr_value, dictionary)
    
    # Recursively decrypt child elements
    for child in element:
        decrypt_element(child, dictionary)


def decrypt_xml(input_file, output_file=None):
    """
    Decrypt an XML file based on an embedded dictionary.
    
    Args:
        input_file: Path to the input XML file
        output_file: Path to the output XML file (optional)
        
    Returns:
        str: The decrypted XML as a string
    """
    # Parse the XML file
    tree = ET.parse(input_file)
    root = tree.getroot()
    
    # Extract the dictionary
    dictionary = extract_dictionary(root)
    
    if not dictionary:
        print("Warning: No dictionary found in XML. No decryption will be performed.")
    
    # Decrypt all elements except the dictionary itself
    for element in root:
        if element.tag != 'dictionary':
            decrypt_element(element, dictionary)
    
    # Convert to string
    xml_string = ET.tostring(root, encoding='unicode')
    
    # Save to file if output file is specified
    if output_file:
        tree.write(output_file, encoding='unicode', xml_declaration=True)
        print(f"Decrypted XML saved to: {output_file}")
    
    return xml_string


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description='Decrypt XML content based on an embedded dictionary'
    )
    parser.add_argument(
        'input_file',
        help='Path to the input XML file'
    )
    parser.add_argument(
        'output_file',
        nargs='?',
        help='Path to the output XML file (optional)'
    )
    parser.add_argument(
        '--print',
        action='store_true',
        help='Print the decrypted XML to stdout'
    )
    
    args = parser.parse_args()
    
    try:
        decrypted_xml = decrypt_xml(args.input_file, args.output_file)
        
        if args.print or not args.output_file:
            print("\nDecrypted XML:")
            print(decrypted_xml)
        
        return 0
    except FileNotFoundError:
        print(f"Error: File '{args.input_file}' not found.", file=sys.stderr)
        return 1
    except ET.ParseError as e:
        print(f"Error: Failed to parse XML: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
