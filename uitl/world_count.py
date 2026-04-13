class WordCounter:
    """字数计算器 - 支持多种平台的计算规则"""

    # 平台计算规则配置
    PLATFORM_RULES = {
        'qidian': {  # 起点中文网
            'count_chinese': True,  # 计中文字符
            'count_english': True,  # 计英文单词（每个单词算1字）
            'count_numbers': True,  # 计数字（连续数字算1字？）
            'count_punctuation': False,  # 不计标点符号
            'count_spaces': False,  # 不计空格
            'english_word_rule': 'word',  # 'word': 每个单词算1字, 'char': 每个字母算1字
            'number_rule': 'continuous',  # 'continuous': 连续数字算1字, 'each': 每个数字算1字
            'description': '起点中文网标准'
        },
        'zongheng': {  # 纵横中文网
            'count_chinese': True,
            'count_english': True,
            'count_numbers': True,
            'count_punctuation': True,  # 计标点符号
            'count_spaces': False,
            'english_word_rule': 'word',
            'number_rule': 'each',  # 每个数字单独计算
            'description': '纵横中文网标准'
        },
        'fanqie': {  # 番茄小说
            'count_chinese': True,
            'count_english': True,
            'count_numbers': True,
            'count_punctuation': True,
            'count_spaces': True,  # 计空格
            'english_word_rule': 'char',  # 每个字母算1字
            'number_rule': 'each',
            'description': '番茄小说标准'
        },
        'traditional': {  # 传统出版
            'count_chinese': True,
            'count_english': False,  # 英文不计入（纯中文出版）
            'count_numbers': True,
            'count_punctuation': True,
            'count_spaces': False,
            'english_word_rule': 'word',
            'number_rule': 'each',
            'description': '传统出版标准'
        },
        'custom': {  # 自定义规则
            'count_chinese': True,
            'count_english': True,
            'count_numbers': True,
            'count_punctuation': True,
            'count_spaces': False,
            'english_word_rule': 'word',
            'number_rule': 'each',
            'description': '自定义规则'
        }
    }

    @classmethod
    def count_words(cls, text: str, platform: str = 'fanqie', custom_rules: dict = None) -> dict:
        """
        统计字数

        Args:
            text: 要统计的文本
            platform: 平台名称 ('qidian', 'zongheng', 'fanqie', 'traditional', 'custom')
            custom_rules: 自定义规则（当platform='custom'时使用）

        Returns:
            dict: 包含详细统计信息的字典
        """
        if not text:
            return {
                'total': 0,
                'chinese': 0,
                'english_words': 0,
                'english_chars': 0,
                'numbers': 0,
                'punctuation': 0,
                'spaces': 0,
                'total_chars': 0,
                'platform': platform,
                'rule_description': cls.PLATFORM_RULES.get(platform, {}).get('description', '')
            }

        # 获取规则
        if platform == 'custom' and custom_rules:
            rules = custom_rules
        else:
            rules = cls.PLATFORM_RULES.get(platform, cls.PLATFORM_RULES['fanqie'])

        # 统计各项
        stats = cls._count_elements(text)

        # 根据规则计算总字数
        total = 0

        # 中文字符
        if rules['count_chinese']:
            total += stats['chinese']

        # 英文处理
        if rules['count_english']:
            if rules['english_word_rule'] == 'word':
                total += stats['english_words']
            else:  # 'char'
                total += stats['english_chars']

        # 数字处理
        if rules['count_numbers']:
            if rules['number_rule'] == 'continuous':
                total += stats['number_groups']
            else:  # 'each'
                total += stats['numbers']

        # 标点符号
        if rules['count_punctuation']:
            total += stats['punctuation']

        # 空格
        if rules['count_spaces']:
            total += stats['spaces']

        stats['total'] = total
        stats['platform'] = platform
        stats['rule_description'] = rules.get('description', '')

        return stats

    @classmethod
    def _count_elements(cls, text: str) -> dict:
        """统计文本中的各种元素"""
        import re

        # 中文字符（包括中文标点）
        chinese_chars = len(re.findall(r'[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]', text))

        # 英文单词和字母
        english_words = len(re.findall(r'[a-zA-Z]+', text))
        english_chars = len(re.findall(r'[a-zA-Z]', text))

        # 数字
        numbers = len(re.findall(r'\d', text))
        number_groups = len(re.findall(r'\d+', text))

        # 标点符号（不包括中文和英文单词、数字）
        punctuation = len(re.findall(r'[^\w\s\u4e00-\u9fff]', text))

        # 空格
        spaces = text.count(' ')

        # 总字符数
        total_chars = len(text)

        return {
            'chinese': chinese_chars,
            'english_words': english_words,
            'english_chars': english_chars,
            'numbers': numbers,
            'number_groups': number_groups,
            'punctuation': punctuation,
            'spaces': spaces,
            'total_chars': total_chars
        }