"""Export Functionality for Multiple Formats"""

import json
from typing import Dict, Any, List
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class NovelExporter:
    """Export novels to various formats"""

    @staticmethod
    def to_txt(novel_data: Dict[str, Any], chapters: List[Dict[str, Any]], filepath: str) -> None:
        """
        Export novel to plain text file.
        
        Args:
            novel_data: Novel metadata
            chapters: List of chapter data
            filepath: Output file path
        """
        with open(filepath, "w", encoding="utf-8") as f:
            # Write header
            f.write(f"{'='*60}\n")
            f.write(f"《{novel_data['title']}》\n")
            f.write(f"作者：{novel_data['author']}\n")
            f.write(f"类型：{novel_data['genre']}\n")
            f.write(f"{'='*60}\n\n")
            
            if novel_data.get('description'):
                f.write(f"简介：\n{novel_data['description']}\n\n")
            
            f.write(f"{'='*60}\n\n")
            
            # Write chapters
            for chapter in chapters:
                f.write(f"第{chapter['chapter_number']}章  {chapter['title']}\n\n")
                f.write(chapter['content'])
                f.write("\n\n")
                f.write("-" * 60)
                f.write("\n\n")
        
        logger.info(f"Novel exported to TXT: {filepath}")

    @staticmethod
    def to_markdown(novel_data: Dict[str, Any], chapters: List[Dict[str, Any]], filepath: str) -> None:
        """
        Export novel to Markdown file.
        
        Args:
            novel_data: Novel metadata
            chapters: List of chapter data
            filepath: Output file path
        """
        with open(filepath, "w", encoding="utf-8") as f:
            # Write header
            f.write(f"# 《{novel_data['title']}》\n\n")
            f.write(f"**作者**：{novel_data['author']}\n\n")
            f.write(f"**类型**：{novel_data['genre']}\n\n")
            
            if novel_data.get('description'):
                f.write(f"## 简介\n\n{novel_data['description']}\n\n")
            
            f.write("---\n\n")
            
            # Write chapters
            for chapter in chapters:
                f.write(f"## 第{chapter['chapter_number']}章  {chapter['title']}\n\n")
                f.write(chapter['content'])
                f.write("\n\n")
        
        logger.info(f"Novel exported to Markdown: {filepath}")

    @staticmethod
    def to_json(novel_data: Dict[str, Any], chapters: List[Dict[str, Any]], filepath: str) -> None:
        """
        Export novel to JSON file.
        
        Args:
            novel_data: Novel metadata
            chapters: List of chapter data
            filepath: Output file path
        """
        data = {
            "novel": novel_data,
            "chapters": chapters,
        }
        
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"Novel exported to JSON: {filepath}")

    @staticmethod
    def to_html(novel_data: Dict[str, Any], chapters: List[Dict[str, Any]], filepath: str) -> None:
        """
        Export novel to HTML file.
        
        Args:
            novel_data: Novel metadata
            chapters: List of chapter data
            filepath: Output file path
        """
        html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{novel_data['title']}</title>
    <style>
        body {{
            font-family: 'SimSun', '微软雅黑', serif;
            line-height: 1.8;
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
            color: #333;
        }}
        .header {{
            text-align: center;
            border-bottom: 2px solid #ddd;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        .title {{
            font-size: 32px;
            font-weight: bold;
            margin-bottom: 10px;
        }}
        .metadata {{
            font-size: 14px;
            color: #666;
        }}
        .description {{
            font-size: 14px;
            margin: 20px 0;
            padding: 10px;
            background-color: #fff9e6;
            border-left: 3px solid #ffb84d;
        }}
        .chapter {{
            page-break-inside: avoid;
            margin-bottom: 40px;
        }}
        .chapter-title {{
            font-size: 20px;
            font-weight: bold;
            margin: 30px 0 20px 0;
            color: #222;
        }}
        .chapter-content {{
            text-align: justify;
            text-indent: 2em;
            font-size: 16px;
            line-height: 1.8;
            white-space: pre-wrap;
        }}
        .divider {{
            text-align: center;
            margin: 30px 0;
            color: #ccc;
        }}
    </style>
</head>
<body>
    <div class="header">
        <div class="title">{novel_data['title']}</div>
        <div class="metadata">
            <p>作者：{novel_data['author']} | 类型：{novel_data['genre']}</p>
        </div>
    </div>"""
        
        if novel_data.get('description'):
            html_content += f'<div class="description"><strong>简介：</strong><br>{novel_data["description"]}</div>'
        
        html_content += '<div class="divider">─ 开始 ─</div>'
        
        for chapter in chapters:
            html_content += f"""
    <div class="chapter">
        <div class="chapter-title">第{chapter['chapter_number']}章  {chapter['title']}</div>
        <div class="chapter-content">{chapter['content']}</div>
    </div>
"""
        
        html_content += """
    <div class="divider">─ 完 ─</div>
</body>
</html>
"""
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        logger.info(f"Novel exported to HTML: {filepath}")

    @staticmethod
    def to_pdf(novel_data: Dict[str, Any], chapters: List[Dict[str, Any]], filepath: str) -> None:
        """
        Export novel to PDF file.
        
        Note: Requires reportlab library
        
        Args:
            novel_data: Novel metadata
            chapters: List of chapter data
            filepath: Output file path
        """
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import cm
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            
            # Try to register Chinese font
            try:
                pdfmetrics.registerFont(TTFont('SimSun', '/System/Library/Fonts/SimSun.ttf'))
            except:
                pass
            
            doc = SimpleDocTemplate(filepath, pagesize=A4, topMargin=2*cm, bottomMargin=2*cm)
            story = []
            styles = getSampleStyleSheet()
            
            # Add title
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor='#333',
                spaceAfter=30,
                alignment=1,
            )
            story.append(Paragraph(f"《{novel_data['title']}》", title_style))
            story.append(Spacer(1, 0.3*cm))
            
            # Add metadata
            metadata = f"作者：{novel_data['author']} | 类型：{novel_data['genre']}"
            story.append(Paragraph(metadata, styles['Normal']))
            story.append(Spacer(1, 0.5*cm))
            
            # Add description
            if novel_data.get('description'):
                story.append(Paragraph("<b>简介：</b>", styles['Heading2']))
                story.append(Paragraph(novel_data['description'], styles['Normal']))
                story.append(Spacer(1, 0.5*cm))
            
            # Add chapters
            for chapter in chapters:
                story.append(PageBreak())
                chapter_title = f"第{chapter['chapter_number']}章  {chapter['title']}"
                story.append(Paragraph(chapter_title, styles['Heading2']))
                story.append(Spacer(1, 0.3*cm))
                story.append(Paragraph(chapter['content'], styles['BodyText']))
            
            doc.build(story)
            logger.info(f"Novel exported to PDF: {filepath}")
        
        except ImportError:
            logger.error("reportlab not installed. Cannot export to PDF.")
            raise

    @staticmethod
    def to_epub(novel_data: Dict[str, Any], chapters: List[Dict[str, Any]], filepath: str) -> None:
        """
        Export novel to EPUB format.
        
        Note: Requires ebooklib library
        
        Args:
            novel_data: Novel metadata
            chapters: List of chapter data
            filepath: Output file path
        """
        try:
            from ebooklib import epub
            
            book = epub.EpubBook()
            
            # Set metadata
            book.set_identifier(f"novel_{novel_data.get('title', 'untitled')}")
            book.set_title(novel_data['title'])
            book.set_language('zh')
            book.add_author(novel_data['author'])
            
            # Add chapters
            epub_chapters = []
            for chapter in chapters:
                c = epub.EpubHtml()
                c.file_name = f"chap_{chapter['chapter_number']:03d}.xhtml"
                c.title = f"第{chapter['chapter_number']}章  {chapter['title']}"
                c.content = f"<h1>{c.title}</h1><p>{chapter['content']}</p>"
                book.add_item(c)
                epub_chapters.append(c)
            
            # Define Table of Contents
            book.toc = epub_chapters
            
            # Add files to EPUB
            book.add_item(epub.EpubNcx())
            book.add_item(epub.EpubNav())
            
            # Create EPUB file
            epub.write_epub(filepath, book, {})
            logger.info(f"Novel exported to EPUB: {filepath}")
        
        except ImportError:
            logger.error("ebooklib not installed. Cannot export to EPUB.")
            raise

    @staticmethod
    def export(
        novel_data: Dict[str, Any],
        chapters: List[Dict[str, Any]],
        filepath: str,
        format: str = "txt"
    ) -> None:
        """
        Export novel to specified format.
        
        Args:
            novel_data: Novel metadata
            chapters: List of chapter data
            filepath: Output file path
            format: Export format (txt, md, json, html, pdf, epub)
        """
        format = format.lower()
        
        if format == "txt":
            NovelExporter.to_txt(novel_data, chapters, filepath)
        elif format == "md" or format == "markdown":
            NovelExporter.to_markdown(novel_data, chapters, filepath)
        elif format == "json":
            NovelExporter.to_json(novel_data, chapters, filepath)
        elif format == "html":
            NovelExporter.to_html(novel_data, chapters, filepath)
        elif format == "pdf":
            NovelExporter.to_pdf(novel_data, chapters, filepath)
        elif format == "epub":
            NovelExporter.to_epub(novel_data, chapters, filepath)
        else:
            raise ValueError(f"Unsupported export format: {format}")
