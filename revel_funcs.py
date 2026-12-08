"""مولّد تلقائياً — مكتبة revel لـ APL.

مكتبة revel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية revel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REVEL_FUNCS = {
    "ريفيل_ارجومينت_بارسير_اسك_قيمة_فور_باراميتير": "revel.argument_parser.ask_value_for_parameter",
    "ريفيل_ارجومينت_بارسير_باراميتير": "revel.argument_parser.Parameter",
    "ريفيل_ارجومينت_بارسير_باراميتيرس_فروم_فونكتيون": "revel.argument_parser.parameters_from_function",
    "ريفيل_ارجومينت_بارسير_بارس_فونكتيون_اسم": "revel.argument_parser.parse_function_name",
    "ريفيل_ارجومينت_بارسير_بارس_فونكتيون_باراميتيرس": "revel.argument_parser.parse_function_parameters",
    "ريفيل_ارجومينت_بارسير_بارس_قيمة": "revel.argument_parser.parse_value",
    "ريفيل_ارجومينت_بارسير_بارسير": "revel.argument_parser.Parser",
    "ريفيل_ارجومينت_بارسير_بارسير_فيد_كثير": "revel.argument_parser.Parser.feed_many",
    "ريفيل_ارجومينت_بارسير_بارسير_فيد_واحد": "revel.argument_parser.Parser.feed_one",
    "ريفيل_ارجومينت_بارسير_بارسير_فينيش": "revel.argument_parser.Parser.finish",
    "ريفيل_رابيدبابي_بارسير_بابي": "revel.rapidbaby.parser.Baby",
    "ريفيل_رابيدبابي_بارسير_بابي_بروسيس": "revel.rapidbaby.parser.Baby.process",
    "ريفيل_رابيدبابي_بارسير_بابي_ريسيت": "revel.rapidbaby.parser.Baby.reset",
    "ريفيل_رابيدبابي_بارسير_بابي_فيد": "revel.rapidbaby.parser.Baby.feed",
    "ريفيل_رابيدبابي_بارسير_بابي_فينيش": "revel.rapidbaby.parser.Baby.finish",
    "ريفيل_رابيدبابي_بارسير_بريبار_بلينتيكست_هيغليغتس": "revel.rapidbaby.parser.prepare_plaintext_highlights",
    "ريفيل_رابيدبابي_ستيليس_ستيل": "revel.rapidbaby.styles.Style",
    "ريفيل_رابيدبابي_ستيليس_ستيل_ضبط": "revel.rapidbaby.styles.StyleSet",
    "ريفيل_رابيدبابي_ستيليس_ستيل_ضبط_أضف_الياس": "revel.rapidbaby.styles.StyleSet.add_alias",
    "ريفيل_رابيدبابي_ستيليس_ستيل_كاتيجوري": "revel.rapidbaby.styles.StyleCategory",
    "ريفيل_رابيدبابي_كومون_يسكاب": "revel.rapidbaby.common.escape",
    "ريفيل_ستيل_باك": "revel.style.Back",
    "ريفيل_ستيل_فور": "revel.style.Fore",
    "ريفيل_ستيل_فورمات": "revel.style.Format",
    "ريفيل_كلي_اب_اب": "revel.cli_app.App",
    "ريفيل_كلي_اب_اب_شغّل": "revel.cli_app.App.run",
    "ريفيل_كلي_اب_اب_كوماند": "revel.cli_app.App.command",
    "ريفيل_كلي_اب_اب_كوماند_2": "revel.cli_app.AppCommand",
    "ريفيل_كلي_اب_باراميتير": "revel.cli_app.Parameter",
    "ريفيل_كومون_ان": "revel.common.an",
    "ريفيل_كومون_بيثون_اسم_إلى_بريتي": "revel.common.python_name_to_pretty",
    "ريفيل_كومون_بيثون_اسم_إلى_كونسول": "revel.common.python_name_to_console",
    "ريفيل_كومون_تشوس_نص": "revel.common.choose_string",
    "ريفيل_كومون_فاصلة_سيباراتيد_قائمة": "revel.common.comma_separated_list",
    "ريفيل_كومون_مولتيلين_ستريب": "revel.common.multiline_strip",
    "ريفيل_ليجاسي_استثناء": "revel.legacy.exception",
    "ريفيل_ليجاسي_بروجريس_بار": "revel.legacy.ProgressBar",
    "ريفيل_ليجاسي_بروجريس_بار_دراو": "revel.legacy.ProgressBar.draw",
    "ريفيل_ليجاسي_بروجريس_بار_كومبليت": "revel.legacy.ProgressBar.complete",
    "ريفيل_ليجاسي_برينت": "revel.legacy.print",
    "ريفيل_ليجاسي_برينت_تشابتير": "revel.legacy.print_chapter",
    "ريفيل_ليجاسي_جلب_دوكيد_ويدجيت": "revel.legacy.get_docked_widget",
    "ريفيل_ليجاسي_خطأ": "revel.legacy.error",
    "ريفيل_ليجاسي_ديبوج": "revel.legacy.debug",
    "ريفيل_ليجاسي_سوكسيس": "revel.legacy.success",
    "ريفيل_ليجاسي_سيليكت_شورت": "revel.legacy.select_short",
    "ريفيل_ليجاسي_سيليكت_يس_نو": "revel.legacy.select_yes_no",
    "ريفيل_ليجاسي_فاتال": "revel.legacy.fatal",
    "ريفيل_ليجاسي_نص_سطر": "revel.legacy.TextLine",
    "ريفيل_ليجاسي_نص_سطر_دراو": "revel.legacy.TextLine.draw",
    "ريفيل_ليجاسي_وارنينج": "revel.legacy.warning",
    "ريفيل_ليجاسي_ونيت": "revel.legacy.Unit",
    "ريفيل_ليجاسي_ونيت_بريتي_ابروكسيمات_قيمة": "revel.legacy.Unit.pretty_approximate_value",
    "ريفيل_ليجاسي_ونيت_فروم_نص": "revel.legacy.Unit.from_string",
    "ريفيل_ليجاسي_ويدجيت": "revel.legacy.Widget",
    "ريفيل_ليجاسي_ويدجيت_دراو": "revel.legacy.Widget.draw",
    "ريفيل_ليجاسي_ويدجيت_مارك_ديرتي": "revel.legacy.Widget.mark_dirty",
    "ريفيل_ليجاسي_ويدجيت_وندوك": "revel.legacy.Widget.undock",
    "ريفيل_ليجاسي_ينبوت": "revel.legacy.input",
    "ريفيل_ليجاسي_ينبوت_مفتاح": "revel.legacy.input_key",
    "ريفيل_ماركوب_ونيسكاب": "revel.markup.unescape",
    "ريفيل_مينو_سيليكت": "revel.menu.select",
    "ريفيل_مينو_سيليكت_مولتيبل": "revel.menu.select_multiple",
    "ريفيل_مينو_سينجل_سيليكت_مينو": "revel.menu.SingleSelectMenu",
    "ريفيل_مينو_سينجل_سيليكت_مينو_دراو_سطر": "revel.menu.SingleSelectMenu.draw_line",
    "ريفيل_مينو_سينجل_سيليكت_مينو_عند_موف_وب_ور_دون": "revel.menu.SingleSelectMenu.on_move_up_or_down",
    "ريفيل_مينو_سينجل_سيليكت_مينو_عند_ينبوت": "revel.menu.SingleSelectMenu.on_input",
    "ريفيل_مينو_مولتي_سيليكت_مينو": "revel.menu.MultiSelectMenu",
    "ريفيل_مينو_مولتي_سيليكت_مينو_دراو_سطر": "revel.menu.MultiSelectMenu.draw_line",
    "ريفيل_مينو_مولتي_سيليكت_مينو_عند_موف_وب_ور_دون": "revel.menu.MultiSelectMenu.on_move_up_or_down",
    "ريفيل_مينو_مولتي_سيليكت_مينو_عند_ينبوت": "revel.menu.MultiSelectMenu.on_input",
    "ريفيل_مينو_مينو": "revel.menu.Menu",
    "ريفيل_مينو_مينو_دراو_سطر": "revel.menu.Menu.draw_line",
    "ريفيل_مينو_مينو_شغّل": "revel.menu.Menu.run",
    "ريفيل_مينو_مينو_عند_موف_وب_ور_دون": "revel.menu.Menu.on_move_up_or_down",
    "ريفيل_مينو_مينو_عند_ينبوت": "revel.menu.Menu.on_input",
    "ريفيل_مينو_مينو_فورك_ريدراو_سطر": "revel.menu.Menu.force_redraw_line",
    "ريفيل_يرورس_ارجومينت_خطأ": "revel.errors.ArgumentError",
    "ريفيل_يرورس_امبيجواوس_خيار_خطأ": "revel.errors.AmbiguousOptionError",
    "ريفيل_يرورس_امبيجواوس_خيار_خطأ_ميساج": "revel.errors.AmbiguousOptionError.message",
    "ريفيل_يرورس_ريفيل_خطأ": "revel.errors.RevelError",
    "ريفيل_يرورس_نو_خيار_جيفين_خطأ": "revel.errors.NoOptionGivenError",
    "ريفيل_يرورس_نو_خيار_جيفين_خطأ_ميساج": "revel.errors.NoOptionGivenError.message",
    "ريفيل_يرورس_نو_سوتش_خيار_خطأ": "revel.errors.NoSuchOptionError",
    "ريفيل_يرورس_نو_سوتش_خيار_خطأ_ميساج": "revel.errors.NoSuchOptionError.message",
}

REVEL_CONSTS = {
    "ريفيل_RESET_ALL": "revel.RESET_ALL",
    "ريفيل_TYPE_تشيكينج": "revel.TYPE_CHECKING",
    "ريفيل_ارجومينت_بارسير_TYPE_تشيكينج": "revel.argument_parser.TYPE_CHECKING",
    "ريفيل_رابيدبابي_بارسير_TYPE_تشيكينج": "revel.rapidbaby.parser.TYPE_CHECKING",
    "ريفيل_رابيدبابي_ستيليس_TYPE_تشيكينج": "revel.rapidbaby.styles.TYPE_CHECKING",
    "ريفيل_رابيدبابي_كومون_TYPE_تشيكينج": "revel.rapidbaby.common.TYPE_CHECKING",
    "ريفيل_ستيل_RESET_ALL": "revel.style.RESET_ALL",
    "ريفيل_ستيل_باك_BLACK": "revel.style.Back.BLACK",
    "ريفيل_ستيل_باك_BLUE": "revel.style.Back.BLUE",
    "ريفيل_ستيل_باك_CYAN": "revel.style.Back.CYAN",
    "ريفيل_ستيل_باك_GREEN": "revel.style.Back.GREEN",
    "ريفيل_ستيل_باك_RED": "revel.style.Back.RED",
    "ريفيل_ستيل_باك_RESET": "revel.style.Back.RESET",
    "ريفيل_ستيل_باك_WHITE": "revel.style.Back.WHITE",
    "ريفيل_ستيل_باك_ماجينتا": "revel.style.Back.MAGENTA",
    "ريفيل_ستيل_باك_يلو": "revel.style.Back.YELLOW",
    "ريفيل_ستيل_فور_BLACK": "revel.style.Fore.BLACK",
    "ريفيل_ستيل_فور_BLUE": "revel.style.Fore.BLUE",
    "ريفيل_ستيل_فور_CYAN": "revel.style.Fore.CYAN",
    "ريفيل_ستيل_فور_GREEN": "revel.style.Fore.GREEN",
    "ريفيل_ستيل_فور_RED": "revel.style.Fore.RED",
    "ريفيل_ستيل_فور_RESET": "revel.style.Fore.RESET",
    "ريفيل_ستيل_فور_WHITE": "revel.style.Fore.WHITE",
    "ريفيل_ستيل_فور_ماجينتا": "revel.style.Fore.MAGENTA",
    "ريفيل_ستيل_فور_يلو": "revel.style.Fore.YELLOW",
    "ريفيل_ستيل_فورمات_BOLD": "revel.style.Format.BOLD",
    "ريفيل_ستيل_فورمات_DIM": "revel.style.Format.DIM",
    "ريفيل_ستيل_فورمات_RESET_BOLD": "revel.style.Format.RESET_BOLD",
    "ريفيل_ستيل_فورمات_RESET_DIM": "revel.style.Format.RESET_DIM",
    "ريفيل_ستيل_فورمات_RESET_ستريكيثراوغ": "revel.style.Format.RESET_STRIKETHROUGH",
    "ريفيل_ستيل_فورمات_RESET_ونديرلينيد": "revel.style.Format.RESET_UNDERLINED",
    "ريفيل_ستيل_فورمات_RESET_يتاليك": "revel.style.Format.RESET_ITALIC",
    "ريفيل_ستيل_فورمات_RESET_ينفيرتيد": "revel.style.Format.RESET_INVERTED",
    "ريفيل_ستيل_فورمات_ستريكيثراوغ": "revel.style.Format.STRIKETHROUGH",
    "ريفيل_ستيل_فورمات_ونديرلينيد": "revel.style.Format.UNDERLINED",
    "ريفيل_ستيل_فورمات_يتاليك": "revel.style.Format.ITALIC",
    "ريفيل_ستيل_فورمات_ينفيرتيد": "revel.style.Format.INVERTED",
    "ريفيل_كلي_اب_TYPE_تشيكينج": "revel.cli_app.TYPE_CHECKING",
    "ريفيل_كومون_TYPE_تشيكينج": "revel.common.TYPE_CHECKING",
    "ريفيل_ليجاسي_TYPE_تشيكينج": "revel.legacy.TYPE_CHECKING",
    "ريفيل_ماركوب_TYPE_تشيكينج": "revel.markup.TYPE_CHECKING",
    "ريفيل_مينو_TYPE_تشيكينج": "revel.menu.TYPE_CHECKING",
    "ريفيل_يرورس_TYPE_تشيكينج": "revel.errors.TYPE_CHECKING",
}

IMPORT_MODULES = ['revel', 'revel.argument_parser', 'revel.cli_app', 'revel.common', 'revel.errors', 'revel.legacy', 'revel.markup', 'revel.menu', 'revel.rapidbaby.common', 'revel.rapidbaby.parser', 'revel.rapidbaby.styles', 'revel.shell_escape', 'revel.style']
IMPORT_CHECK = r"(?<![\w.])(?:revel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REVEL_HELP = [
    "# revel - مكتبة revel للغة APL",
]

_REVEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _revel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REVEL_CONSTS:
        return REVEL_CONSTS[word]
    if word in REVEL_FUNCS:
        return REVEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REVEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REVEL_TOKEN.sub(_revel_replace, text)
