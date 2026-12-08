# مكتبة revel للغة APL

مكتبة revel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `revel`.

## التثبيت

```
عمار مكتبة تحميل revel
```

أو من داخل مشروعك:

```apl
استورد revel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `revel`، فلازم تكون متسطبة:

```
pip install revel
```

## الكلمات اللي بتضيفها

**128 عنصراً عربياً** (الدوال: 85، الثوابت: 43).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريفيل_ارجومينت_بارسير_اسك_قيمة_فور_باراميتير` | `revel.argument_parser.ask_value_for_parameter` | دالة |
| `ريفيل_ارجومينت_بارسير_باراميتير` | `revel.argument_parser.Parameter` | دالة |
| `ريفيل_ارجومينت_بارسير_باراميتيرس_فروم_فونكتيون` | `revel.argument_parser.parameters_from_function` | دالة |
| `ريفيل_ارجومينت_بارسير_بارس_فونكتيون_اسم` | `revel.argument_parser.parse_function_name` | دالة |
| `ريفيل_ارجومينت_بارسير_بارس_فونكتيون_باراميتيرس` | `revel.argument_parser.parse_function_parameters` | دالة |
| `ريفيل_ارجومينت_بارسير_بارس_قيمة` | `revel.argument_parser.parse_value` | دالة |
| `ريفيل_ارجومينت_بارسير_بارسير` | `revel.argument_parser.Parser` | دالة |
| `ريفيل_ارجومينت_بارسير_بارسير_فيد_كثير` | `revel.argument_parser.Parser.feed_many` | دالة |
| `ريفيل_ارجومينت_بارسير_بارسير_فيد_واحد` | `revel.argument_parser.Parser.feed_one` | دالة |
| `ريفيل_ارجومينت_بارسير_بارسير_فينيش` | `revel.argument_parser.Parser.finish` | دالة |
| `ريفيل_رابيدبابي_بارسير_بابي` | `revel.rapidbaby.parser.Baby` | دالة |
| `ريفيل_رابيدبابي_بارسير_بابي_بروسيس` | `revel.rapidbaby.parser.Baby.process` | دالة |
| `ريفيل_رابيدبابي_بارسير_بابي_ريسيت` | `revel.rapidbaby.parser.Baby.reset` | دالة |
| `ريفيل_رابيدبابي_بارسير_بابي_فيد` | `revel.rapidbaby.parser.Baby.feed` | دالة |
| `ريفيل_رابيدبابي_بارسير_بابي_فينيش` | `revel.rapidbaby.parser.Baby.finish` | دالة |
| `ريفيل_رابيدبابي_بارسير_بريبار_بلينتيكست_هيغليغتس` | `revel.rapidbaby.parser.prepare_plaintext_highlights` | دالة |
| `ريفيل_رابيدبابي_ستيليس_ستيل` | `revel.rapidbaby.styles.Style` | دالة |
| `ريفيل_رابيدبابي_ستيليس_ستيل_ضبط` | `revel.rapidbaby.styles.StyleSet` | دالة |
| `ريفيل_رابيدبابي_ستيليس_ستيل_ضبط_أضف_الياس` | `revel.rapidbaby.styles.StyleSet.add_alias` | دالة |
| `ريفيل_رابيدبابي_ستيليس_ستيل_كاتيجوري` | `revel.rapidbaby.styles.StyleCategory` | دالة |
| `ريفيل_رابيدبابي_كومون_يسكاب` | `revel.rapidbaby.common.escape` | دالة |
| `ريفيل_ستيل_باك` | `revel.style.Back` | دالة |
| `ريفيل_ستيل_فور` | `revel.style.Fore` | دالة |
| `ريفيل_ستيل_فورمات` | `revel.style.Format` | دالة |
| `ريفيل_كلي_اب_اب` | `revel.cli_app.App` | دالة |
| `ريفيل_كلي_اب_اب_شغّل` | `revel.cli_app.App.run` | دالة |
| `ريفيل_كلي_اب_اب_كوماند` | `revel.cli_app.App.command` | دالة |
| `ريفيل_كلي_اب_اب_كوماند_2` | `revel.cli_app.AppCommand` | دالة |
| `ريفيل_كلي_اب_باراميتير` | `revel.cli_app.Parameter` | دالة |
| `ريفيل_كومون_ان` | `revel.common.an` | دالة |
| `ريفيل_كومون_بيثون_اسم_إلى_بريتي` | `revel.common.python_name_to_pretty` | دالة |
| `ريفيل_كومون_بيثون_اسم_إلى_كونسول` | `revel.common.python_name_to_console` | دالة |
| `ريفيل_كومون_تشوس_نص` | `revel.common.choose_string` | دالة |
| `ريفيل_كومون_فاصلة_سيباراتيد_قائمة` | `revel.common.comma_separated_list` | دالة |
| `ريفيل_كومون_مولتيلين_ستريب` | `revel.common.multiline_strip` | دالة |
| `ريفيل_ليجاسي_استثناء` | `revel.legacy.exception` | دالة |
| `ريفيل_ليجاسي_بروجريس_بار` | `revel.legacy.ProgressBar` | دالة |
| `ريفيل_ليجاسي_بروجريس_بار_دراو` | `revel.legacy.ProgressBar.draw` | دالة |
| `ريفيل_ليجاسي_بروجريس_بار_كومبليت` | `revel.legacy.ProgressBar.complete` | دالة |
| `ريفيل_ليجاسي_برينت` | `revel.legacy.print` | دالة |
| `ريفيل_ليجاسي_برينت_تشابتير` | `revel.legacy.print_chapter` | دالة |
| `ريفيل_ليجاسي_جلب_دوكيد_ويدجيت` | `revel.legacy.get_docked_widget` | دالة |
| `ريفيل_ليجاسي_خطأ` | `revel.legacy.error` | دالة |
| `ريفيل_ليجاسي_ديبوج` | `revel.legacy.debug` | دالة |
| `ريفيل_ليجاسي_سوكسيس` | `revel.legacy.success` | دالة |
| `ريفيل_ليجاسي_سيليكت_شورت` | `revel.legacy.select_short` | دالة |
| `ريفيل_ليجاسي_سيليكت_يس_نو` | `revel.legacy.select_yes_no` | دالة |
| `ريفيل_ليجاسي_فاتال` | `revel.legacy.fatal` | دالة |
| `ريفيل_ليجاسي_نص_سطر` | `revel.legacy.TextLine` | دالة |
| `ريفيل_ليجاسي_نص_سطر_دراو` | `revel.legacy.TextLine.draw` | دالة |
| `ريفيل_ليجاسي_وارنينج` | `revel.legacy.warning` | دالة |
| `ريفيل_ليجاسي_ونيت` | `revel.legacy.Unit` | دالة |
| `ريفيل_ليجاسي_ونيت_بريتي_ابروكسيمات_قيمة` | `revel.legacy.Unit.pretty_approximate_value` | دالة |
| `ريفيل_ليجاسي_ونيت_فروم_نص` | `revel.legacy.Unit.from_string` | دالة |
| `ريفيل_ليجاسي_ويدجيت` | `revel.legacy.Widget` | دالة |
| `ريفيل_ليجاسي_ويدجيت_دراو` | `revel.legacy.Widget.draw` | دالة |
| `ريفيل_ليجاسي_ويدجيت_مارك_ديرتي` | `revel.legacy.Widget.mark_dirty` | دالة |
| `ريفيل_ليجاسي_ويدجيت_وندوك` | `revel.legacy.Widget.undock` | دالة |
| `ريفيل_ليجاسي_ينبوت` | `revel.legacy.input` | دالة |
| `ريفيل_ليجاسي_ينبوت_مفتاح` | `revel.legacy.input_key` | دالة |
| `ريفيل_ماركوب_ونيسكاب` | `revel.markup.unescape` | دالة |
| `ريفيل_مينو_سيليكت` | `revel.menu.select` | دالة |
| `ريفيل_مينو_سيليكت_مولتيبل` | `revel.menu.select_multiple` | دالة |
| `ريفيل_مينو_سينجل_سيليكت_مينو` | `revel.menu.SingleSelectMenu` | دالة |
| `ريفيل_مينو_سينجل_سيليكت_مينو_دراو_سطر` | `revel.menu.SingleSelectMenu.draw_line` | دالة |
| `ريفيل_مينو_سينجل_سيليكت_مينو_عند_موف_وب_ور_دون` | `revel.menu.SingleSelectMenu.on_move_up_or_down` | دالة |
| `ريفيل_مينو_سينجل_سيليكت_مينو_عند_ينبوت` | `revel.menu.SingleSelectMenu.on_input` | دالة |
| `ريفيل_مينو_مولتي_سيليكت_مينو` | `revel.menu.MultiSelectMenu` | دالة |
| `ريفيل_مينو_مولتي_سيليكت_مينو_دراو_سطر` | `revel.menu.MultiSelectMenu.draw_line` | دالة |
| `ريفيل_مينو_مولتي_سيليكت_مينو_عند_موف_وب_ور_دون` | `revel.menu.MultiSelectMenu.on_move_up_or_down` | دالة |
| `ريفيل_مينو_مولتي_سيليكت_مينو_عند_ينبوت` | `revel.menu.MultiSelectMenu.on_input` | دالة |
| `ريفيل_مينو_مينو` | `revel.menu.Menu` | دالة |
| `ريفيل_مينو_مينو_دراو_سطر` | `revel.menu.Menu.draw_line` | دالة |
| `ريفيل_مينو_مينو_شغّل` | `revel.menu.Menu.run` | دالة |
| `ريفيل_مينو_مينو_عند_موف_وب_ور_دون` | `revel.menu.Menu.on_move_up_or_down` | دالة |
| `ريفيل_مينو_مينو_عند_ينبوت` | `revel.menu.Menu.on_input` | دالة |
| `ريفيل_مينو_مينو_فورك_ريدراو_سطر` | `revel.menu.Menu.force_redraw_line` | دالة |
| `ريفيل_يرورس_ارجومينت_خطأ` | `revel.errors.ArgumentError` | دالة |
| `ريفيل_يرورس_امبيجواوس_خيار_خطأ` | `revel.errors.AmbiguousOptionError` | دالة |
| `ريفيل_يرورس_امبيجواوس_خيار_خطأ_ميساج` | `revel.errors.AmbiguousOptionError.message` | دالة |
| `ريفيل_يرورس_ريفيل_خطأ` | `revel.errors.RevelError` | دالة |
| `ريفيل_يرورس_نو_خيار_جيفين_خطأ` | `revel.errors.NoOptionGivenError` | دالة |
| `ريفيل_يرورس_نو_خيار_جيفين_خطأ_ميساج` | `revel.errors.NoOptionGivenError.message` | دالة |
| `ريفيل_يرورس_نو_سوتش_خيار_خطأ` | `revel.errors.NoSuchOptionError` | دالة |
| `ريفيل_يرورس_نو_سوتش_خيار_خطأ_ميساج` | `revel.errors.NoSuchOptionError.message` | دالة |
| `ريفيل_RESET_ALL` | `revel.RESET_ALL` | ثابت |
| `ريفيل_TYPE_تشيكينج` | `revel.TYPE_CHECKING` | ثابت |
| `ريفيل_ارجومينت_بارسير_TYPE_تشيكينج` | `revel.argument_parser.TYPE_CHECKING` | ثابت |
| `ريفيل_رابيدبابي_بارسير_TYPE_تشيكينج` | `revel.rapidbaby.parser.TYPE_CHECKING` | ثابت |
| `ريفيل_رابيدبابي_ستيليس_TYPE_تشيكينج` | `revel.rapidbaby.styles.TYPE_CHECKING` | ثابت |
| `ريفيل_رابيدبابي_كومون_TYPE_تشيكينج` | `revel.rapidbaby.common.TYPE_CHECKING` | ثابت |
| `ريفيل_ستيل_RESET_ALL` | `revel.style.RESET_ALL` | ثابت |
| `ريفيل_ستيل_باك_BLACK` | `revel.style.Back.BLACK` | ثابت |
| `ريفيل_ستيل_باك_BLUE` | `revel.style.Back.BLUE` | ثابت |
| `ريفيل_ستيل_باك_CYAN` | `revel.style.Back.CYAN` | ثابت |
| `ريفيل_ستيل_باك_GREEN` | `revel.style.Back.GREEN` | ثابت |
| `ريفيل_ستيل_باك_RED` | `revel.style.Back.RED` | ثابت |
| `ريفيل_ستيل_باك_RESET` | `revel.style.Back.RESET` | ثابت |
| `ريفيل_ستيل_باك_WHITE` | `revel.style.Back.WHITE` | ثابت |
| `ريفيل_ستيل_باك_ماجينتا` | `revel.style.Back.MAGENTA` | ثابت |
| `ريفيل_ستيل_باك_يلو` | `revel.style.Back.YELLOW` | ثابت |
| `ريفيل_ستيل_فور_BLACK` | `revel.style.Fore.BLACK` | ثابت |
| `ريفيل_ستيل_فور_BLUE` | `revel.style.Fore.BLUE` | ثابت |
| `ريفيل_ستيل_فور_CYAN` | `revel.style.Fore.CYAN` | ثابت |
| `ريفيل_ستيل_فور_GREEN` | `revel.style.Fore.GREEN` | ثابت |
| `ريفيل_ستيل_فور_RED` | `revel.style.Fore.RED` | ثابت |
| `ريفيل_ستيل_فور_RESET` | `revel.style.Fore.RESET` | ثابت |
| `ريفيل_ستيل_فور_WHITE` | `revel.style.Fore.WHITE` | ثابت |
| `ريفيل_ستيل_فور_ماجينتا` | `revel.style.Fore.MAGENTA` | ثابت |
| `ريفيل_ستيل_فور_يلو` | `revel.style.Fore.YELLOW` | ثابت |
| `ريفيل_ستيل_فورمات_BOLD` | `revel.style.Format.BOLD` | ثابت |
| `ريفيل_ستيل_فورمات_DIM` | `revel.style.Format.DIM` | ثابت |
| `ريفيل_ستيل_فورمات_RESET_BOLD` | `revel.style.Format.RESET_BOLD` | ثابت |
| `ريفيل_ستيل_فورمات_RESET_DIM` | `revel.style.Format.RESET_DIM` | ثابت |
| `ريفيل_ستيل_فورمات_RESET_ستريكيثراوغ` | `revel.style.Format.RESET_STRIKETHROUGH` | ثابت |
| `ريفيل_ستيل_فورمات_RESET_ونديرلينيد` | `revel.style.Format.RESET_UNDERLINED` | ثابت |
| `ريفيل_ستيل_فورمات_RESET_يتاليك` | `revel.style.Format.RESET_ITALIC` | ثابت |
| `ريفيل_ستيل_فورمات_RESET_ينفيرتيد` | `revel.style.Format.RESET_INVERTED` | ثابت |
| `ريفيل_ستيل_فورمات_ستريكيثراوغ` | `revel.style.Format.STRIKETHROUGH` | ثابت |
| `ريفيل_ستيل_فورمات_ونديرلينيد` | `revel.style.Format.UNDERLINED` | ثابت |
| `ريفيل_ستيل_فورمات_يتاليك` | `revel.style.Format.ITALIC` | ثابت |
| `ريفيل_ستيل_فورمات_ينفيرتيد` | `revel.style.Format.INVERTED` | ثابت |
| `ريفيل_كلي_اب_TYPE_تشيكينج` | `revel.cli_app.TYPE_CHECKING` | ثابت |
| `ريفيل_كومون_TYPE_تشيكينج` | `revel.common.TYPE_CHECKING` | ثابت |
| `ريفيل_ليجاسي_TYPE_تشيكينج` | `revel.legacy.TYPE_CHECKING` | ثابت |
| `ريفيل_ماركوب_TYPE_تشيكينج` | `revel.markup.TYPE_CHECKING` | ثابت |
| `ريفيل_مينو_TYPE_تشيكينج` | `revel.menu.TYPE_CHECKING` | ثابت |
| `ريفيل_يرورس_TYPE_تشيكينج` | `revel.errors.TYPE_CHECKING` | ثابت |
