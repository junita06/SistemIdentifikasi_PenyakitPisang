#!/usr/bin/env python3
"""
Script untuk membersihkan file variasi gambar yang sudah tidak digunakan
"""

import os
import glob
from datetime import datetime, timedelta

def cleanup_variations(directory='static/test_variations', max_age_hours=24):
    """
    Membersihkan file variasi gambar yang lebih tua dari max_age_hours
    
    Args:
        directory (str): Direktori yang akan dibersihkan
        max_age_hours (int): Maksimal umur file dalam jam sebelum dihapus
    """
    if not os.path.exists(directory):
        print(f"Direktori {directory} tidak ditemukan.")
        return
    
    # Hitung waktu cutoff
    cutoff_time = datetime.now() - timedelta(hours=max_age_hours)
    
    # Cari semua file gambar di direktori
    image_extensions = ['*.jpg', '*.jpeg', '*.png']
    files_to_delete = []
    
    for ext in image_extensions:
        pattern = os.path.join(directory, ext)
        files = glob.glob(pattern)
        files_to_delete.extend(files)
    
    deleted_count = 0
    
    for file_path in files_to_delete:
        try:
            # Dapatkan waktu modifikasi file
            file_mtime = datetime.fromtimestamp(os.path.getmtime(file_path))
            
            # Jika file lebih tua dari cutoff_time, hapus
            if file_mtime < cutoff_time:
                os.remove(file_path)
                deleted_count += 1
                print(f"Dihapus: {file_path}")
                
        except Exception as e:
            print(f"Error menghapus {file_path}: {e}")
    
    print(f"\nPembersihan selesai. {deleted_count} file dihapus.")
    
    # Tampilkan file yang tersisa
    remaining_files = []
    for ext in image_extensions:
        pattern = os.path.join(directory, ext)
        files = glob.glob(pattern)
        remaining_files.extend(files)
    
    if remaining_files:
        print(f"\nFile yang tersisa ({len(remaining_files)}):")
        for file_path in remaining_files:
            file_mtime = datetime.fromtimestamp(os.path.getmtime(file_path))
            print(f"  {os.path.basename(file_path)} - {file_mtime.strftime('%Y-%m-%d %H:%M:%S')}")
    else:
        print("\nTidak ada file yang tersisa.")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Membersihkan file variasi gambar lama')
    parser.add_argument('--directory', default='static/test_variations', 
                       help='Direktori yang akan dibersihkan (default: static/test_variations)')
    parser.add_argument('--max-age', type=int, default=24,
                       help='Maksimal umur file dalam jam sebelum dihapus (default: 24)')
    parser.add_argument('--dry-run', action='store_true',
                       help='Hanya tampilkan file yang akan dihapus tanpa menghapus')
    
    args = parser.parse_args()
    
    if args.dry_run:
        print("DRY RUN - Tidak akan menghapus file apapun")
        print(f"File yang akan dihapus (lebih tua dari {args.max_age} jam):")
        
        if not os.path.exists(args.directory):
            print(f"Direktori {args.directory} tidak ditemukan.")
            exit(1)
        
        cutoff_time = datetime.now() - timedelta(hours=args.max_age)
        image_extensions = ['*.jpg', '*.jpeg', '*.png']
        
        for ext in image_extensions:
            pattern = os.path.join(args.directory, ext)
            files = glob.glob(pattern)
            
            for file_path in files:
                try:
                    file_mtime = datetime.fromtimestamp(os.path.getmtime(file_path))
                    if file_mtime < cutoff_time:
                        print(f"  {file_path} - {file_mtime.strftime('%Y-%m-%d %H:%M:%S')}")
                except Exception as e:
                    print(f"Error membaca {file_path}: {e}")
    else:
        cleanup_variations(args.directory, args.max_age) 