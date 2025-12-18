from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os
import random
import string

def generate_random_text(length):
    """ランダムなテキストを生成"""
    return ''.join(random.choices(string.ascii_letters + string.digits + ' ', k=length))

def create_text_only_pdf(filename, num_pages):
    """テキストのみのPDFを生成"""
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    for page_num in range(num_pages):
        # タイトル
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 50, f"Document Page {page_num + 1}/{num_pages}")

        # サブタイトル
        c.setFont("Helvetica", 10)
        c.drawString(50, height - 75, f"File: {os.path.basename(filename)}")

        # テキストコンテンツ
        c.setFont("Helvetica", 10)
        y_position = height - 110

        # 各ページに65行のテキストを追加
        for line_num in range(65):
            if y_position < 50:
                break
            text = generate_random_text(95)
            c.drawString(50, y_position, text)
            y_position -= 11

        c.showPage()

    c.save()

    file_size = os.path.getsize(filename) / 1024  # KB単位
    return file_size

def test_page_size(output_dir="test_pdfs"):
    """1ページあたりのサイズをテスト"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print("Testing page sizes...")
    print("-" * 50)

    test_cases = [1, 5, 10, 20, 30, 40, 50]

    for pages in test_cases:
        filename = os.path.join(output_dir, f"test_{pages}pages.pdf")
        file_size = create_text_only_pdf(filename, pages)
        size_per_page = file_size / pages
        print(f"{pages:2d} pages: {file_size:7.2f} KB (avg: {size_per_page:.2f} KB/page)")

    print("-" * 50)
    print("\nTest files created in 'test_pdfs' directory.")
    print("Check the results and determine the optimal page count for 500KB.")

def create_pdf_with_target_size(filename, target_size_kb=500, size_per_page=None):
    """目標サイズに基づいてPDFを生成"""
    if size_per_page is None:
        # テスト結果から: 約6.6 KB/page
        size_per_page = 6.6

    # 必要なページ数を計算
    estimated_pages = round(target_size_kb / size_per_page)

    file_size = create_text_only_pdf(filename, estimated_pages)

    return file_size, estimated_pages

def generate_multiple_pdfs(count=1000, target_size_kb=500, size_per_page=None, output_dir="generated_pdfs"):
    """複数のPDFを生成"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print(f"Generating {count} PDF files (target: {target_size_kb}KB each)...")
    if size_per_page:
        print(f"Using {size_per_page:.2f} KB per page")

    total_size = 0
    for i in range(count):
        filename = os.path.join(output_dir, f"document_{i+1:04d}.pdf")
        file_size, pages = create_pdf_with_target_size(filename, target_size_kb, size_per_page)
        total_size += file_size

        if (i + 1) % 100 == 0:
            avg_size = total_size / (i + 1)
            print(f"Generated {i + 1}/{count} files... (Average size: {avg_size:.2f} KB)")

    avg_size = total_size / count
    print(f"\nCompleted! Generated {count} files.")
    print(f"Average file size: {avg_size:.2f} KB")
    print(f"Total size: {total_size/1024:.2f} MB")
    print(f"Output directory: '{output_dir}'")

if __name__ == "__main__":
    # テスト結果に基づいて1000個のPDFを生成
    # 1ページあたり約6.6KB、500KB ÷ 6.6KB = 約76ページ
    generate_multiple_pdfs(count=4000, target_size_kb=500, size_per_page=6.6)