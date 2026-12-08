"""مولّد تلقائياً — مكتبة sensirion_i2c_sfm3304 لـ APL.

مكتبة sensirion_i2c_sfm3304 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sensirion_i2c_sfm3304، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SENSIRION_I2C_SFM3304_FUNCS = {
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك": "sensirion_i2c_sfm3304.device.Sfm3304Device",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_إيقاف_كونتينواوس_ميسوريمينت": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.stop_continuous_measurement",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_اقرأ_سكال_وفسيت_ونيت": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.read_scale_offset_unit",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_اقرأ_ضرب_يدينتيفير": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.read_product_identifier",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_اقرأ_ميسوريمينت_بيانات_راو": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.read_measurement_data_raw",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_اقرأ_ميسوريمينت_فلو_راو": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.read_measurement_flow_raw",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_بدء_كونتينواوس_ميسوريمينت": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.start_continuous_measurement",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_بدء_كونتينواوس_ميسوريمينت_ويث_صفّي": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.start_continuous_measurement_with_filter",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_كونفيجور_افيراجينج": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.configure_averaging",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_يكسيت_نوم": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.exit_sleep",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_أساس_ينتير_نوم": "sensirion_i2c_sfm3304.device.Sfm3304DeviceBase.enter_sleep",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_اقرأ_ميسوريمينت_بيانات": "sensirion_i2c_sfm3304.device.Sfm3304Device.read_measurement_data",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_اقرأ_ميسوريمينت_فلو": "sensirion_i2c_sfm3304.device.Sfm3304Device.read_measurement_flow",
    "سينسيريون_ي_2_ك_سفم_3304_ديفيك_سفم_3304_ديفيك_سفم_3304": "sensirion_i2c_sfm3304.device.Sfm3304Device.sfm3304",
    "سينسيريون_ي_2_ك_سفم_3304_ريسبونس_بروفيدير_سفم_3304_ريسبونس_بروفيدير": "sensirion_i2c_sfm3304.response_provider.Sfm3304ResponseProvider",
    "سينسيريون_ي_2_ك_سفم_3304_ريسبونس_بروفيدير_سفم_3304_ريسبونس_بروفيدير_جلب_يد": "sensirion_i2c_sfm3304.response_provider.Sfm3304ResponseProvider.get_id",
    "سينسيريون_ي_2_ك_سفم_3304_ريسبونس_بروفيدير_سفم_3304_ريسبونس_بروفيدير_هاندل_كوماند": "sensirion_i2c_sfm3304.response_provider.Sfm3304ResponseProvider.handle_command",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_إيقاف_كونتينواوس_ميسوريمينت": "sensirion_i2c_sfm3304.commands.StopContinuousMeasurement",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_إيقاف_كونتينواوس_ميسوريمينت_باك": "sensirion_i2c_sfm3304.commands.StopContinuousMeasurement.pack",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_سكال_وفسيت_ونيت": "sensirion_i2c_sfm3304.commands.ReadScaleOffsetUnit",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_سكال_وفسيت_ونيت_باك": "sensirion_i2c_sfm3304.commands.ReadScaleOffsetUnit.pack",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_ضرب_يدينتيفير": "sensirion_i2c_sfm3304.commands.ReadProductIdentifier",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_ضرب_يدينتيفير_باك": "sensirion_i2c_sfm3304.commands.ReadProductIdentifier.pack",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_ميسوريمينت_بيانات_راو": "sensirion_i2c_sfm3304.commands.ReadMeasurementDataRaw",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_ميسوريمينت_بيانات_راو_باك": "sensirion_i2c_sfm3304.commands.ReadMeasurementDataRaw.pack",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_ميسوريمينت_فلو_راو": "sensirion_i2c_sfm3304.commands.ReadMeasurementFlowRaw",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_ميسوريمينت_فلو_راو_باك": "sensirion_i2c_sfm3304.commands.ReadMeasurementFlowRaw.pack",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_بدء_كونتينواوس_ميسوريمينت": "sensirion_i2c_sfm3304.commands.StartContinuousMeasurement",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_بدء_كونتينواوس_ميسوريمينت_باك": "sensirion_i2c_sfm3304.commands.StartContinuousMeasurement.pack",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_بدء_كونتينواوس_ميسوريمينت_ويث_صفّي": "sensirion_i2c_sfm3304.commands.StartContinuousMeasurementWithFilter",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_بدء_كونتينواوس_ميسوريمينت_ويث_صفّي_باك": "sensirion_i2c_sfm3304.commands.StartContinuousMeasurementWithFilter.pack",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_خطأ_كود_T": "sensirion_i2c_sfm3304.commands.ErrorCodeT",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_ستاتوس_كلمة_T": "sensirion_i2c_sfm3304.commands.StatusWordT",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_صفّي_خيارات": "sensirion_i2c_sfm3304.commands.FilterOptions",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_فلو_ونيت_T": "sensirion_i2c_sfm3304.commands.FlowUnitT",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_كونفيجور_افيراجينج": "sensirion_i2c_sfm3304.commands.ConfigureAveraging",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_كونفيجور_افيراجينج_باك": "sensirion_i2c_sfm3304.commands.ConfigureAveraging.pack",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_يكسيت_نوم": "sensirion_i2c_sfm3304.commands.ExitSleep",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_يكسيت_نوم_باك": "sensirion_i2c_sfm3304.commands.ExitSleep.pack",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_ينتير_نوم": "sensirion_i2c_sfm3304.commands.EnterSleep",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_ينتير_نوم_باك": "sensirion_i2c_sfm3304.commands.EnterSleep.pack",
    "سينسيريون_ي_2_ك_سفم_3304_نتيجة_أنواع_سيجنال_تيمبيراتور": "sensirion_i2c_sfm3304.result_types.SignalTemperature",
    "سينسيريون_ي_2_ك_سفم_3304_نتيجة_أنواع_سيجنال_فلو": "sensirion_i2c_sfm3304.result_types.SignalFlow",
}

SENSIRION_I2C_SFM3304_CONSTS = {
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_إيقاف_كونتينواوس_ميسوريمينت_CMD_ID": "sensirion_i2c_sfm3304.commands.StopContinuousMeasurement.CMD_ID",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_سكال_وفسيت_ونيت_CMD_ID": "sensirion_i2c_sfm3304.commands.ReadScaleOffsetUnit.CMD_ID",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_اقرأ_ضرب_يدينتيفير_CMD_ID": "sensirion_i2c_sfm3304.commands.ReadProductIdentifier.CMD_ID",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_بدء_كونتينواوس_ميسوريمينت_CMD_ID": "sensirion_i2c_sfm3304.commands.StartContinuousMeasurement.CMD_ID",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_بدء_كونتينواوس_ميسوريمينت_ويث_صفّي_CMD_ID": "sensirion_i2c_sfm3304.commands.StartContinuousMeasurementWithFilter.CMD_ID",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_كونفيجور_افيراجينج_CMD_ID": "sensirion_i2c_sfm3304.commands.ConfigureAveraging.CMD_ID",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_يكسيت_نوم_CMD_ID": "sensirion_i2c_sfm3304.commands.ExitSleep.CMD_ID",
    "سينسيريون_ي_2_ك_سفم_3304_كوماندس_ينتير_نوم_CMD_ID": "sensirion_i2c_sfm3304.commands.EnterSleep.CMD_ID",
}

IMPORT_MODULES = ['sensirion_i2c_sfm3304', 'sensirion_i2c_sfm3304.commands', 'sensirion_i2c_sfm3304.device', 'sensirion_i2c_sfm3304.response_provider', 'sensirion_i2c_sfm3304.result_types']
IMPORT_CHECK = r"(?<![\w.])(?:sensirion_i2c_sfm3304)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SENSIRION_I2C_SFM3304_HELP = [
    "# sensirion_i2c_sfm3304 - مكتبة sensirion_i2c_sfm3304 للغة APL",
]

_SENSIRION_I2C_SFM3304_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sensirion_i2c_sfm3304_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SENSIRION_I2C_SFM3304_CONSTS:
        return SENSIRION_I2C_SFM3304_CONSTS[word]
    if word in SENSIRION_I2C_SFM3304_FUNCS:
        return SENSIRION_I2C_SFM3304_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SENSIRION_I2C_SFM3304_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SENSIRION_I2C_SFM3304_TOKEN.sub(_sensirion_i2c_sfm3304_replace, text)
