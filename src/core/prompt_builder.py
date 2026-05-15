"""Prompt Construction for Novel Generation"""

from typing import Optional
import logging

logger = logging.getLogger(__name__)


class PromptBuilder:
    """Build prompts for novel generation"""

    def build_chapter_prompt(
        self,
        novel_title: str,
        genre: str,
        chapter_number: int,
        chapter_title: str,
        context: str,
        target_words: int = 1000,
        style: Optional[str] = None,
    ) -> str:
        """
        Build a prompt for chapter generation.
        
        Args:
            novel_title: Title of the novel
            genre: Genre of the novel
            chapter_number: Chapter number
            chapter_title: Chapter title
            context: Context/plot for this chapter
            target_words: Target word count
            style: Optional writing style
            
        Returns:
            Formatted prompt string
        """
        style_instruction = f"以{style}的风格" if style else ""
        
        prompt = f"""你是一个专业的小说创意写手，正在创作一部{genre}小说。

小说信息：
- 小说名称：《{novel_title}》
- 小说类型：{genre}
- 当前章节：第{chapter_number}章
- 章节标题：{chapter_title}

章节背景和要求：
{context}

写作要求：
1. 字数要求：大约{target_words}字
2. {style_instruction}进行创作
3. 保持故事的连贯性和吸引力
4. 使用生动的描写和对话来推进情节
5. 加入适当的细节描写和人物心理活动
6. 确保章节的开头和结尾自然流畅

现在请创作第{chapter_number}章的内容："""
        
        return prompt

    def build_continuation_prompt(
        self,
        chapter_content: str,
        context: str,
        target_words: int = 500,
    ) -> str:
        """
        Build a prompt for continuing an existing chapter.
        
        Args:
            chapter_content: Existing chapter content
            context: Additional context
            target_words: Target additional words
            
        Returns:
            Formatted continuation prompt
        """
        # Get last 500 characters as context
        recent_content = chapter_content[-500:] if len(chapter_content) > 500 else chapter_content
        
        prompt = f"""继续之前的小说创作。

前文内容（最后部分）：
{recent_content}

续写要求：
- 字数要求：大约{target_words}字
- 保持前文的风格和语气
- 自然流畅地接续故事
- 保持人物性格的一致性

补充信息：
{context}

现在请继续创作故事："""
        
        return prompt

    def build_revision_prompt(
        self,
        original_content: str,
        revision_notes: str,
    ) -> str:
        """
        Build a prompt for revising chapter content.
        
        Args:
            original_content: Original chapter content
            revision_notes: Notes for revision
            
        Returns:
            Formatted revision prompt
        """
        prompt = f"""请根据以下修改意见重新编辑和优化这段小说内容。

原始内容：
{original_content}

修改建议：
{revision_notes}

修改要求：
1. 保持原文的核心情节不变
2. 根据建议进行改进
3. 提升文字的质量和可读性
4. 确保改后的内容更吸引人

请输出修改后的内容："""
        
        return prompt

    def build_outline_prompt(
        self,
        novel_title: str,
        genre: str,
        synopsis: str,
        chapters_count: int = 10,
    ) -> str:
        """
        Build a prompt for creating novel outline.
        
        Args:
            novel_title: Novel title
            genre: Novel genre
            synopsis: Novel synopsis
            chapters_count: Number of chapters
            
        Returns:
            Formatted outline prompt
        """
        prompt = f"""请为以下小说创作一个详细的章节大纲。

小说信息：
- 标题：《{novel_title}》
- 类型：{genre}
- 简介：{synopsis}
- 计划章节数：{chapters_count}

大纲要求：
1. 每个章节需要一个标题和简要描述（50-100字）
2. 确保情节发展符合{genre}小说的特点
3. 章节之间要有逻辑连接
4. 包含起承转合的结构
5. 标注主要转折点和高潮

请按以下格式输出：
第1章：[标题] - [描述]
第2章：[标题] - [描述]
...

现在请创建大纲："""
        
        return prompt
