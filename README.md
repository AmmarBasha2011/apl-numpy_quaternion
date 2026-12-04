# مكتبة numpy_quaternion للغة APL

مكتبة quaternion للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `quaternion`.

## التثبيت

```
عمار مكتبة تحميل numpy_quaternion
```

أو من داخل مشروعك:

```apl
استورد quaternion
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `quaternion`، فلازم تكون متسطبة:

```
pip install numpy-quaternion
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 74، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كواتيرنيون_اس_روتاتيون_فيكتور` | `quaternion.as_rotation_vector` | دالة |
| `كواتيرنيون_اس_روتاتيون_ماتريكس` | `quaternion.as_rotation_matrix` | دالة |
| `كواتيرنيون_اس_سبينور_اري` | `quaternion.as_spinor_array` | دالة |
| `كواتيرنيون_اس_سفيريكال_كوردس` | `quaternion.as_spherical_coords` | دالة |
| `كواتيرنيون_اس_عشري_اري` | `quaternion.as_float_array` | دالة |
| `كواتيرنيون_اس_فيكتور_جزء` | `quaternion.as_vector_part` | دالة |
| `كواتيرنيون_اس_كوات_اري` | `quaternion.as_quat_array` | دالة |
| `كواتيرنيون_اس_يولير_انجليس` | `quaternion.as_euler_angles` | دالة |
| `كواتيرنيون_الكلوس` | `quaternion.allclose` | دالة |
| `كواتيرنيون_دوّر_فيكتورس` | `quaternion.rotate_vectors` | دالة |
| `كواتيرنيون_فروم_روتاتيون_فيكتور` | `quaternion.from_rotation_vector` | دالة |
| `كواتيرنيون_فروم_روتاتيون_ماتريكس` | `quaternion.from_rotation_matrix` | دالة |
| `كواتيرنيون_فروم_سفيريكال_كوردس` | `quaternion.from_spherical_coords` | دالة |
| `كواتيرنيون_فروم_عشري_اري` | `quaternion.from_float_array` | دالة |
| `كواتيرنيون_فروم_فيكتور_جزء` | `quaternion.from_vector_part` | دالة |
| `كواتيرنيون_فروم_يولير_انجليس` | `quaternion.from_euler_angles` | دالة |
| `كواتيرنيون_كالكولوس_سبلين_ديريفاتيف` | `quaternion.calculus.spline_derivative` | دالة |
| `كواتيرنيون_كالكولوس_سبلين_ديفينيت_ينتيجرال` | `quaternion.calculus.spline_definite_integral` | دالة |
| `كواتيرنيون_كالكولوس_سبلين_يفالواتيون` | `quaternion.calculus.spline_evaluation` | دالة |
| `كواتيرنيون_كالكولوس_سبلين_ينديفينيت_ينتيجرال` | `quaternion.calculus.spline_indefinite_integral` | دالة |
| `كواتيرنيون_كالكولوس_فد_ديريفاتيف` | `quaternion.calculus.fd_derivative` | دالة |
| `كواتيرنيون_كالكولوس_فد_ديفينيت_ينتيجرال` | `quaternion.calculus.fd_definite_integral` | دالة |
| `كواتيرنيون_كواتيرنيون` | `quaternion.quaternion` | دالة |
| `كواتيرنيون_كواتيرنيون_ابس` | `quaternion.quaternion.abs` | دالة |
| `كواتيرنيون_كواتيرنيون_ابسولوت` | `quaternion.quaternion.absolute` | دالة |
| `كواتيرنيون_كواتيرنيون_انجل` | `quaternion.quaternion.angle` | دالة |
| `كواتيرنيون_كواتيرنيون_باريتي_انتيسيميتريك_جزء` | `quaternion.quaternion.parity_antisymmetric_part` | دالة |
| `كواتيرنيون_كواتيرنيون_باريتي_كونجوجات` | `quaternion.quaternion.parity_conjugate` | دالة |
| `كواتيرنيون_كواتيرنيون_باريتي_متماثل_جزء` | `quaternion.quaternion.parity_symmetric_part` | دالة |
| `كواتيرنيون_كواتيرنيون_جريتير` | `quaternion.quaternion.greater` | دالة |
| `كواتيرنيون_كواتيرنيون_جريتير_يكوال` | `quaternion.quaternion.greater_equal` | دالة |
| `كواتيرنيون_كواتيرنيون_ريسيبروكال` | `quaternion.quaternion.reciprocal` | دالة |
| `كواتيرنيون_كواتيرنيون_ز_باريتي_انتيسيميتريك_جزء` | `quaternion.quaternion.z_parity_antisymmetric_part` | دالة |
| `كواتيرنيون_كواتيرنيون_ز_باريتي_كونجوجات` | `quaternion.quaternion.z_parity_conjugate` | دالة |
| `كواتيرنيون_كواتيرنيون_ز_باريتي_متماثل_جزء` | `quaternion.quaternion.z_parity_symmetric_part` | دالة |
| `كواتيرنيون_كواتيرنيون_سجل` | `quaternion.quaternion.log` | دالة |
| `كواتيرنيون_كواتيرنيون_سقرت` | `quaternion.quaternion.sqrt` | دالة |
| `كواتيرنيون_كواتيرنيون_سكوار` | `quaternion.quaternion.square` | دالة |
| `كواتيرنيون_كواتيرنيون_كس_باريتي_انتيسيميتريك_جزء` | `quaternion.quaternion.x_parity_antisymmetric_part` | دالة |
| `كواتيرنيون_كواتيرنيون_كس_باريتي_كونجوجات` | `quaternion.quaternion.x_parity_conjugate` | دالة |
| `كواتيرنيون_كواتيرنيون_كس_باريتي_متماثل_جزء` | `quaternion.quaternion.x_parity_symmetric_part` | دالة |
| `كواتيرنيون_كواتيرنيون_كوبيسيجن` | `quaternion.quaternion.copysign` | دالة |
| `كواتيرنيون_كواتيرنيون_كونج` | `quaternion.quaternion.conj` | دالة |
| `كواتيرنيون_كواتيرنيون_كونجوجات` | `quaternion.quaternion.conjugate` | دالة |
| `كواتيرنيون_كواتيرنيون_ليس` | `quaternion.quaternion.less` | دالة |
| `كواتيرنيون_كواتيرنيون_ليس_يكوال` | `quaternion.quaternion.less_equal` | دالة |
| `كواتيرنيون_كواتيرنيون_نوت_يكوال` | `quaternion.quaternion.not_equal` | دالة |
| `كواتيرنيون_كواتيرنيون_نورم` | `quaternion.quaternion.norm` | دالة |
| `كواتيرنيون_كواتيرنيون_نورماليزيد` | `quaternion.quaternion.normalized` | دالة |
| `كواتيرنيون_كواتيرنيون_نونزيرو` | `quaternion.quaternion.nonzero` | دالة |
| `كواتيرنيون_كواتيرنيون_وقت_سيريس_ابيندينج_اري` | `quaternion.quaternion_time_series.appending_array` | دالة |
| `كواتيرنيون_كواتيرنيون_وقت_سيريس_ابيندينج_اري_ألحق` | `quaternion.quaternion_time_series.appending_array.append` | دالة |
| `كواتيرنيون_كواتيرنيون_وقت_سيريس_انجولار_فيلوسيتي` | `quaternion.quaternion_time_series.angular_velocity` | دالة |
| `كواتيرنيون_كواتيرنيون_وقت_سيريس_سكواد` | `quaternion.quaternion_time_series.squad` | دالة |
| `كواتيرنيون_كواتيرنيون_وقت_سيريس_سليرب` | `quaternion.quaternion_time_series.slerp` | دالة |
| `كواتيرنيون_كواتيرنيون_وقت_سيريس_مينيمال_روتاتيون` | `quaternion.quaternion_time_series.minimal_rotation` | دالة |
| `كواتيرنيون_كواتيرنيون_وقت_سيريس_ونفليب_روتورس` | `quaternion.quaternion_time_series.unflip_rotors` | دالة |
| `كواتيرنيون_كواتيرنيون_وقت_سيريس_ينتيجرات_انجولار_فيلوسيتي` | `quaternion.quaternion_time_series.integrate_angular_velocity` | دالة |
| `كواتيرنيون_كواتيرنيون_ي_باريتي_انتيسيميتريك_جزء` | `quaternion.quaternion.y_parity_antisymmetric_part` | دالة |
| `كواتيرنيون_كواتيرنيون_ي_باريتي_كونجوجات` | `quaternion.quaternion.y_parity_conjugate` | دالة |
| `كواتيرنيون_كواتيرنيون_ي_باريتي_متماثل_جزء` | `quaternion.quaternion.y_parity_symmetric_part` | دالة |
| `كواتيرنيون_كواتيرنيون_يسفينيت` | `quaternion.quaternion.isfinite` | دالة |
| `كواتيرنيون_كواتيرنيون_يسنان` | `quaternion.quaternion.isnan` | دالة |
| `كواتيرنيون_كواتيرنيون_يسينف` | `quaternion.quaternion.isinf` | دالة |
| `كواتيرنيون_كواتيرنيون_يكسب` | `quaternion.quaternion.exp` | دالة |
| `كواتيرنيون_كواتيرنيون_يكوال` | `quaternion.quaternion.equal` | دالة |
| `كواتيرنيون_كواتيرنيون_ينفيرس` | `quaternion.quaternion.inverse` | دالة |
| `كواتيرنيون_مينس_متوسط_روتور_ين_تشوردال_متري` | `quaternion.means.mean_rotor_in_chordal_metric` | دالة |
| `كواتيرنيون_مينس_متوسط_روتور_ين_ينترينسيك_متري` | `quaternion.means.mean_rotor_in_intrinsic_metric` | دالة |
| `كواتيرنيون_مينس_وبتيمال_اليجنمينت_ين_تشوردال_متري` | `quaternion.means.optimal_alignment_in_chordal_metric` | دالة |
| `كواتيرنيون_مينس_وبتيمال_اليجنمينت_ين_يوكليدين_متري` | `quaternion.means.optimal_alignment_in_Euclidean_metric` | دالة |
| `كواتيرنيون_نومبي_كواتيرنيون_سكواد_يفالوات` | `quaternion.numpy_quaternion.squad_evaluate` | دالة |
| `كواتيرنيون_نومبي_كواتيرنيون_سليرب_يفالوات` | `quaternion.numpy_quaternion.slerp_evaluate` | دالة |
| `كواتيرنيون_يسكلوس` | `quaternion.isclose` | دالة |
| `كواتيرنيون_نومبا_غلاف_GOT_NUMBA` | `quaternion.numba_wrapper.GOT_NUMBA` | ثابت |
| `كواتيرنيون_نومبا_غلاف_IS_PY3` | `quaternion.numba_wrapper.IS_PY3` | ثابت |
