"""مولّد تلقائياً — مكتبة numpy_quaternion لـ APL.

مكتبة quaternion للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية quaternion، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUMPY_QUATERNION_FUNCS = {
    "كواتيرنيون_اس_روتاتيون_فيكتور": "quaternion.as_rotation_vector",
    "كواتيرنيون_اس_روتاتيون_ماتريكس": "quaternion.as_rotation_matrix",
    "كواتيرنيون_اس_سبينور_اري": "quaternion.as_spinor_array",
    "كواتيرنيون_اس_سفيريكال_كوردس": "quaternion.as_spherical_coords",
    "كواتيرنيون_اس_عشري_اري": "quaternion.as_float_array",
    "كواتيرنيون_اس_فيكتور_جزء": "quaternion.as_vector_part",
    "كواتيرنيون_اس_كوات_اري": "quaternion.as_quat_array",
    "كواتيرنيون_اس_يولير_انجليس": "quaternion.as_euler_angles",
    "كواتيرنيون_الكلوس": "quaternion.allclose",
    "كواتيرنيون_دوّر_فيكتورس": "quaternion.rotate_vectors",
    "كواتيرنيون_فروم_روتاتيون_فيكتور": "quaternion.from_rotation_vector",
    "كواتيرنيون_فروم_روتاتيون_ماتريكس": "quaternion.from_rotation_matrix",
    "كواتيرنيون_فروم_سفيريكال_كوردس": "quaternion.from_spherical_coords",
    "كواتيرنيون_فروم_عشري_اري": "quaternion.from_float_array",
    "كواتيرنيون_فروم_فيكتور_جزء": "quaternion.from_vector_part",
    "كواتيرنيون_فروم_يولير_انجليس": "quaternion.from_euler_angles",
    "كواتيرنيون_كالكولوس_سبلين_ديريفاتيف": "quaternion.calculus.spline_derivative",
    "كواتيرنيون_كالكولوس_سبلين_ديفينيت_ينتيجرال": "quaternion.calculus.spline_definite_integral",
    "كواتيرنيون_كالكولوس_سبلين_يفالواتيون": "quaternion.calculus.spline_evaluation",
    "كواتيرنيون_كالكولوس_سبلين_ينديفينيت_ينتيجرال": "quaternion.calculus.spline_indefinite_integral",
    "كواتيرنيون_كالكولوس_فد_ديريفاتيف": "quaternion.calculus.fd_derivative",
    "كواتيرنيون_كالكولوس_فد_ديفينيت_ينتيجرال": "quaternion.calculus.fd_definite_integral",
    "كواتيرنيون_كواتيرنيون": "quaternion.quaternion",
    "كواتيرنيون_كواتيرنيون_ابس": "quaternion.quaternion.abs",
    "كواتيرنيون_كواتيرنيون_ابسولوت": "quaternion.quaternion.absolute",
    "كواتيرنيون_كواتيرنيون_انجل": "quaternion.quaternion.angle",
    "كواتيرنيون_كواتيرنيون_باريتي_انتيسيميتريك_جزء": "quaternion.quaternion.parity_antisymmetric_part",
    "كواتيرنيون_كواتيرنيون_باريتي_كونجوجات": "quaternion.quaternion.parity_conjugate",
    "كواتيرنيون_كواتيرنيون_باريتي_متماثل_جزء": "quaternion.quaternion.parity_symmetric_part",
    "كواتيرنيون_كواتيرنيون_جريتير": "quaternion.quaternion.greater",
    "كواتيرنيون_كواتيرنيون_جريتير_يكوال": "quaternion.quaternion.greater_equal",
    "كواتيرنيون_كواتيرنيون_ريسيبروكال": "quaternion.quaternion.reciprocal",
    "كواتيرنيون_كواتيرنيون_ز_باريتي_انتيسيميتريك_جزء": "quaternion.quaternion.z_parity_antisymmetric_part",
    "كواتيرنيون_كواتيرنيون_ز_باريتي_كونجوجات": "quaternion.quaternion.z_parity_conjugate",
    "كواتيرنيون_كواتيرنيون_ز_باريتي_متماثل_جزء": "quaternion.quaternion.z_parity_symmetric_part",
    "كواتيرنيون_كواتيرنيون_سجل": "quaternion.quaternion.log",
    "كواتيرنيون_كواتيرنيون_سقرت": "quaternion.quaternion.sqrt",
    "كواتيرنيون_كواتيرنيون_سكوار": "quaternion.quaternion.square",
    "كواتيرنيون_كواتيرنيون_كس_باريتي_انتيسيميتريك_جزء": "quaternion.quaternion.x_parity_antisymmetric_part",
    "كواتيرنيون_كواتيرنيون_كس_باريتي_كونجوجات": "quaternion.quaternion.x_parity_conjugate",
    "كواتيرنيون_كواتيرنيون_كس_باريتي_متماثل_جزء": "quaternion.quaternion.x_parity_symmetric_part",
    "كواتيرنيون_كواتيرنيون_كوبيسيجن": "quaternion.quaternion.copysign",
    "كواتيرنيون_كواتيرنيون_كونج": "quaternion.quaternion.conj",
    "كواتيرنيون_كواتيرنيون_كونجوجات": "quaternion.quaternion.conjugate",
    "كواتيرنيون_كواتيرنيون_ليس": "quaternion.quaternion.less",
    "كواتيرنيون_كواتيرنيون_ليس_يكوال": "quaternion.quaternion.less_equal",
    "كواتيرنيون_كواتيرنيون_نوت_يكوال": "quaternion.quaternion.not_equal",
    "كواتيرنيون_كواتيرنيون_نورم": "quaternion.quaternion.norm",
    "كواتيرنيون_كواتيرنيون_نورماليزيد": "quaternion.quaternion.normalized",
    "كواتيرنيون_كواتيرنيون_نونزيرو": "quaternion.quaternion.nonzero",
    "كواتيرنيون_كواتيرنيون_وقت_سيريس_ابيندينج_اري": "quaternion.quaternion_time_series.appending_array",
    "كواتيرنيون_كواتيرنيون_وقت_سيريس_ابيندينج_اري_ألحق": "quaternion.quaternion_time_series.appending_array.append",
    "كواتيرنيون_كواتيرنيون_وقت_سيريس_انجولار_فيلوسيتي": "quaternion.quaternion_time_series.angular_velocity",
    "كواتيرنيون_كواتيرنيون_وقت_سيريس_سكواد": "quaternion.quaternion_time_series.squad",
    "كواتيرنيون_كواتيرنيون_وقت_سيريس_سليرب": "quaternion.quaternion_time_series.slerp",
    "كواتيرنيون_كواتيرنيون_وقت_سيريس_مينيمال_روتاتيون": "quaternion.quaternion_time_series.minimal_rotation",
    "كواتيرنيون_كواتيرنيون_وقت_سيريس_ونفليب_روتورس": "quaternion.quaternion_time_series.unflip_rotors",
    "كواتيرنيون_كواتيرنيون_وقت_سيريس_ينتيجرات_انجولار_فيلوسيتي": "quaternion.quaternion_time_series.integrate_angular_velocity",
    "كواتيرنيون_كواتيرنيون_ي_باريتي_انتيسيميتريك_جزء": "quaternion.quaternion.y_parity_antisymmetric_part",
    "كواتيرنيون_كواتيرنيون_ي_باريتي_كونجوجات": "quaternion.quaternion.y_parity_conjugate",
    "كواتيرنيون_كواتيرنيون_ي_باريتي_متماثل_جزء": "quaternion.quaternion.y_parity_symmetric_part",
    "كواتيرنيون_كواتيرنيون_يسفينيت": "quaternion.quaternion.isfinite",
    "كواتيرنيون_كواتيرنيون_يسنان": "quaternion.quaternion.isnan",
    "كواتيرنيون_كواتيرنيون_يسينف": "quaternion.quaternion.isinf",
    "كواتيرنيون_كواتيرنيون_يكسب": "quaternion.quaternion.exp",
    "كواتيرنيون_كواتيرنيون_يكوال": "quaternion.quaternion.equal",
    "كواتيرنيون_كواتيرنيون_ينفيرس": "quaternion.quaternion.inverse",
    "كواتيرنيون_مينس_متوسط_روتور_ين_تشوردال_متري": "quaternion.means.mean_rotor_in_chordal_metric",
    "كواتيرنيون_مينس_متوسط_روتور_ين_ينترينسيك_متري": "quaternion.means.mean_rotor_in_intrinsic_metric",
    "كواتيرنيون_مينس_وبتيمال_اليجنمينت_ين_تشوردال_متري": "quaternion.means.optimal_alignment_in_chordal_metric",
    "كواتيرنيون_مينس_وبتيمال_اليجنمينت_ين_يوكليدين_متري": "quaternion.means.optimal_alignment_in_Euclidean_metric",
    "كواتيرنيون_نومبي_كواتيرنيون_سكواد_يفالوات": "quaternion.numpy_quaternion.squad_evaluate",
    "كواتيرنيون_نومبي_كواتيرنيون_سليرب_يفالوات": "quaternion.numpy_quaternion.slerp_evaluate",
    "كواتيرنيون_يسكلوس": "quaternion.isclose",
}

NUMPY_QUATERNION_CONSTS = {
    "كواتيرنيون_نومبا_غلاف_GOT_NUMBA": "quaternion.numba_wrapper.GOT_NUMBA",
    "كواتيرنيون_نومبا_غلاف_IS_PY3": "quaternion.numba_wrapper.IS_PY3",
}

IMPORT_MODULES = ['quaternion', 'quaternion.calculus', 'quaternion.means', 'quaternion.numba_wrapper', 'quaternion.numpy_quaternion', 'quaternion.quaternion_time_series']
IMPORT_CHECK = r"(?<![\w.])(?:quaternion)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUMPY_QUATERNION_HELP = [
    "# numpy_quaternion - مكتبة quaternion للغة APL",
]

_NUMPY_QUATERNION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _numpy_quaternion_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUMPY_QUATERNION_CONSTS:
        return NUMPY_QUATERNION_CONSTS[word]
    if word in NUMPY_QUATERNION_FUNCS:
        return NUMPY_QUATERNION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUMPY_QUATERNION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUMPY_QUATERNION_TOKEN.sub(_numpy_quaternion_replace, text)
