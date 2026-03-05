"""Zig syntax highlighter."""

from PySide6.QtGui import QSyntaxHighlighter, QTextCharFormat, QColor, QFont
from PySide6.QtCore import QRegularExpression


class ZigHighlighter(QSyntaxHighlighter):
    """Syntax highlighter for Zig programming language."""
    
    def __init__(self, document):
        super().__init__(document)
        
        self.rules = []
        
        # ---- Keywords ----
        keyword_format = QTextCharFormat()
        keyword_format.setForeground(QColor("#C586C0"))
        keyword_format.setFontWeight(QFont.Bold)
        
        keywords = [
            # Control flow
            "if", "else", "switch", "while", "for", "break", "continue",
            "return", "defer", "errdefer", "unreachable",
            # Types and declarations
            "const", "var", "fn", "struct", "enum", "union", "error",
            "packed", "extern", "export", "pub", "inline", "noinline",
            "comptime", "callconv", "volatile", "allowzero", "align",
            "linksection", "threadlocal",
            # Special
            "try", "catch", "orelse", "and", "or", "asm", "async", "await",
            "suspend", "resume", "nosuspend", "anyframe",
            # Testing
            "test", "usingnamespace",
        ]
        
        for word in keywords:
            pattern = QRegularExpression(rf"\b{word}\b")
            self.rules.append((pattern, keyword_format))
        
        # ---- Built-in types ----
        type_format = QTextCharFormat()
        type_format.setForeground(QColor("#4EC9B0"))
        
        types = [
            "i8", "u8", "i16", "u16", "i32", "u32", "i64", "u64", "i128", "u128",
            "isize", "usize", "c_short", "c_ushort", "c_int", "c_uint",
            "c_long", "c_ulong", "c_longlong", "c_ulonglong", "c_longdouble",
            "f16", "f32", "f64", "f128",
            "bool", "void", "noreturn", "type", "anyerror", "comptime_int",
            "comptime_float", "anytype", "anyframe",
        ]
        
        for typ in types:
            pattern = QRegularExpression(rf"\b{typ}\b")
            self.rules.append((pattern, type_format))
        
        # ---- Built-in functions ----
        builtin_format = QTextCharFormat()
        builtin_format.setForeground(QColor("#DCDCAA"))
        
        self.rules.append((QRegularExpression(r"@\w+"), builtin_format))
        
        # ---- Strings ----
        string_format = QTextCharFormat()
        string_format.setForeground(QColor("#CE9178"))
        
        # Regular strings
        self.rules.append((QRegularExpression(r'"[^"\\]*(\\.[^"\\]*)*"'), string_format))
        
        # Multi-line strings
        self.rules.append((QRegularExpression(r'\\\\[^\n]*'), string_format))
        
        # Character literals
        self.rules.append((QRegularExpression(r"'[^'\\]'|'\\.'"), string_format))
        
        # ---- Comments ----
        comment_format = QTextCharFormat()
        comment_format.setForeground(QColor("#6A9955"))
        comment_format.setFontItalic(True)
        
        # Line comments
        self.rules.append((QRegularExpression(r"//[^\n]*"), comment_format))
        
        # Doc comments
        doc_comment_format = QTextCharFormat()
        doc_comment_format.setForeground(QColor("#6A9955"))
        doc_comment_format.setFontItalic(True)
        doc_comment_format.setFontWeight(QFont.Bold)
        
        self.rules.append((QRegularExpression(r"///[^\n]*"), doc_comment_format))
        
        # ---- Numbers ----
        number_format = QTextCharFormat()
        number_format.setForeground(QColor("#B5CEA8"))
        
        # Hex, octal, binary
        self.rules.append((QRegularExpression(r"\b0x[0-9a-fA-F_]+\b"), number_format))
        self.rules.append((QRegularExpression(r"\b0o[0-7_]+\b"), number_format))
        self.rules.append((QRegularExpression(r"\b0b[01_]+\b"), number_format))
        
        # Decimal and floats
        self.rules.append((QRegularExpression(r"\b\d+\.?\d*([eE][+-]?\d+)?\b"), number_format))
        
        # ---- Boolean literals ----
        bool_format = QTextCharFormat()
        bool_format.setForeground(QColor("#569CD6"))
        
        self.rules.append((QRegularExpression(r"\b(true|false|null|undefined)\b"), bool_format))
        
        # ---- Function definitions ----
        function_format = QTextCharFormat()
        function_format.setForeground(QColor("#DCDCAA"))
        
        self.rules.append((QRegularExpression(r"\bfn\s+(\w+)"), function_format))
    
    def highlightBlock(self, text):
        """Apply syntax highlighting to a block of text."""
        for pattern, fmt in self.rules:
            iterator = pattern.globalMatch(text)
            while iterator.hasNext():
                match = iterator.next()
                self.setFormat(
                    match.capturedStart(),
                    match.capturedLength(),
                    fmt
                )
