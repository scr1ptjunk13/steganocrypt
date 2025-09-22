#!/usr/bin/env python3
"""
Compression Comparison Analysis for Steganocrypt
Compares compressed vs uncompressed text embedding in steganography
"""

import gzip
import os
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import Steganography

def textToBin(text):
    """Convert text to binary string"""
    return ''.join(format(ord(char), '08b') for char in text)

def binToDna(bstr):
    """Convert binary to DNA bases"""
    outputStr = ''
    for start in range(0, len(bstr), 2):
        word = bstr[start:start+2]
        if word == '00': outputStr += 'A'
        elif word == '01': outputStr += 'T'
        elif word == '10': outputStr += 'C'
        elif word == '11': outputStr += 'G'
    return outputStr

def dnaToAscii(dstr):
    """Convert DNA to ASCII with factor multiplication"""
    factor = 7
    f_list = []
    da_list = [ord(c) for c in dstr]
    for a in da_list:
        a = a * factor
        f_list.append(a)
    f_joined = " ".join(str(n) for n in f_list)
    return f_joined

def compress_data(data):
    """Compress data using gzip"""
    return gzip.compress(data.encode('utf-8'))

def encrypt_data(data, key):
    """Encrypt data using AES-256-CFB"""
    cipher = AES.new(key, AES.MODE_CFB)
    ciphertext = cipher.encrypt(data.encode('utf-8') if isinstance(data, str) else data)
    return cipher.iv + ciphertext

def analyze_compression_benefits(test_message):
    """Analyze compression benefits for steganography"""
    print(f"\n{'='*60}")
    print(f"COMPRESSION ANALYSIS FOR: '{test_message}'")
    print(f"{'='*60}")
    
    # Generate AES key
    key = get_random_bytes(32)
    
    # Step 1: Text to Binary to DNA
    binary_data = textToBin(test_message)
    dna_data = binToDna(binary_data)
    ascii_data = dnaToAscii(dna_data)
    
    print(f"\n📝 Original Text: '{test_message}'")
    print(f"📏 Text Length: {len(test_message)} characters")
    print(f"🧬 DNA Encoded Length: {len(ascii_data)} characters")
    
    # WITHOUT COMPRESSION PATH
    print(f"\n🚫 WITHOUT COMPRESSION:")
    uncompressed_encrypted = encrypt_data(ascii_data, key)
    uncompressed_size = len(uncompressed_encrypted)
    print(f"   📦 Encrypted Size: {uncompressed_size} bytes")
    
    # WITH COMPRESSION PATH  
    print(f"\n✅ WITH COMPRESSION:")
    compressed_data = compress_data(ascii_data)
    compressed_encrypted = encrypt_data(compressed_data, key)
    compressed_size = len(compressed_encrypted)
    print(f"   🗜️  Compressed Size: {len(compressed_data)} bytes")
    print(f"   📦 Encrypted Size: {compressed_size} bytes")
    
    # COMPARISON ANALYSIS
    size_reduction = uncompressed_size - compressed_size
    compression_ratio = (size_reduction / uncompressed_size) * 100
    
    print(f"\n📊 COMPARISON RESULTS:")
    print(f"   💾 Size Reduction: {size_reduction} bytes")
    print(f"   📈 Compression Ratio: {compression_ratio:.1f}%")
    print(f"   🎯 Space Saved: {compression_ratio:.1f}% less data to hide")
    
    # STEGANOGRAPHY IMPACT
    print(f"\n🖼️  STEGANOGRAPHY IMPACT:")
    print(f"   📸 Pixels needed (uncompressed): {uncompressed_size * 8} pixels")
    print(f"   📸 Pixels needed (compressed): {compressed_size * 8} pixels")
    print(f"   🎨 Pixel reduction: {(uncompressed_size - compressed_size) * 8} pixels")
    
    return {
        'original_size': len(test_message),
        'dna_size': len(ascii_data),
        'uncompressed_encrypted': uncompressed_size,
        'compressed_encrypted': compressed_size,
        'compression_ratio': compression_ratio,
        'pixels_saved': (uncompressed_size - compressed_size) * 8
    }

def run_comprehensive_analysis():
    """Run analysis on different message sizes"""
    test_messages = [
        "Hello World",
        "This is a confidential message that needs to be hidden securely.",
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.",
        "A" * 1000,  # 1KB of repeated text
        "The quick brown fox jumps over the lazy dog. " * 50  # Repetitive text
    ]
    
    results = []
    
    for i, message in enumerate(test_messages, 1):
        print(f"\n{'#'*60}")
        print(f"TEST CASE {i}")
        result = analyze_compression_benefits(message)
        results.append(result)
    
    # SUMMARY TABLE
    print(f"\n{'='*80}")
    print(f"COMPREHENSIVE SUMMARY TABLE")
    print(f"{'='*80}")
    print(f"{'Test':<6} {'Original':<10} {'DNA Size':<10} {'Uncompressed':<13} {'Compressed':<12} {'Saved %':<8} {'Pixels Saved':<12}")
    print(f"{'-'*80}")
    
    for i, result in enumerate(results, 1):
        print(f"{i:<6} {result['original_size']:<10} {result['dna_size']:<10} {result['uncompressed_encrypted']:<13} {result['compressed_encrypted']:<12} {result['compression_ratio']:<8.1f} {result['pixels_saved']:<12}")
    
    print(f"\n🎯 KEY FINDINGS:")
    avg_compression = sum(r['compression_ratio'] for r in results) / len(results)
    print(f"   📈 Average Compression Ratio: {avg_compression:.1f}%")
    print(f"   💡 Compression is MORE effective with:")
    print(f"      - Longer messages")
    print(f"      - Repetitive text patterns")
    print(f"      - Structured data")
    print(f"   🚀 Benefits for Steganography:")
    print(f"      - Fewer pixels needed in cover image")
    print(f"      - Better hiding capacity")
    print(f"      - Reduced visual distortion")

if __name__ == "__main__":
    print("🧬 STEGANOCRYPT COMPRESSION ANALYSIS")
    print("Analyzing the benefits of compression in steganographic embedding")
    
    run_comprehensive_analysis()
    
    print(f"\n{'='*80}")
    print("✅ Analysis Complete! Use this data for your presentation.")
    print("💡 This demonstrates why compression is crucial in Steganocrypt!")
    print(f"{'='*80}")
