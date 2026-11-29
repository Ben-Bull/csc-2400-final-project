# FARM-RATE TABLES  (crops per second, copied from the spreadsheet)
#
#    table[farm size level][speed level]
#      farm size level = level of farm expansion    (0 = 1x1 ... 9 = 32x32)
#      speed level     = level of drone speed       (0 ... 5)
#    Numbers are rounded to 4 decimals.

# Hay            (Hay sheet)
HAY = [
    #   speed 0   speed 1   speed 2   speed 3   speed 4   speed 5
    [ 0.9741,  1.4394,  1.3900,  1.4599,  1.6340,  1.2121],   # farm 1x1
    [ 0.9903,  1.4820,  1.9578,  2.6090,  3.5088,  5.3942],   # farm 1x3
    [ 0.9903,  1.4820,  2.2179,  3.3185,  4.9650,  6.3081],   # farm 3x3
    [ 0.9918,  1.4857,  2.2254,  3.3333,  4.9927,  7.4534],   # farm 4x4
    [ 0.9931,  1.4887,  2.2330,  3.3451,  5.0140,  7.5104],   # farm 6x6
    [ 0.9937,  1.4900,  2.2350,  3.3511,  5.0227,  7.5279],   # farm 8x8
    [ 0.9942,  1.4911,  2.2366,  3.3542,  5.0295,  7.5412],   # farm 12x12
    [ 0.9945,  1.4915,  2.2373,  3.3555,  5.0322,  7.5466],   # farm 16x16
    [ 0.9946,  1.4919,  2.2378,  3.3564,  5.0343,  7.5505],   # farm 22x22
    [ 0.9948,  1.4921,  2.2381,  3.3571,  5.0355,  7.5527],   # farm 32x32
]

# Wood, bushes (used until Trees is bought)
WOOD_BUSHES = [
    #   speed 0   speed 1   speed 2   speed 3   speed 4   speed 5
    [ 0.1332,  0.1110,  0.1664,  0.0281,  0.0422,  0.0633],   # farm 1x1
    [ 0.4486,  0.6045,  0.5968,  0.4468,  0.3722,  0.0418],   # farm 1x3
    [ 0.6120,  0.8452,  1.2642,  1.6702,  1.3032,  1.1628],   # farm 3x3
    [ 0.6429,  0.8896,  1.3016,  1.9488,  2.9176,  2.3636],   # farm 4x4
    [ 0.6381,  0.9564,  1.3819,  2.0081,  3.0091,  4.5046],   # farm 6x6
    [ 0.6379,  0.9563,  1.4345,  2.0593,  3.0553,  4.5770],   # farm 8x8
    [ 0.6350,  0.9522,  1.4284,  2.1418,  3.1178,  4.6493],   # farm 12x12
    [ 0.6343,  0.9513,  1.4269,  2.1399,  3.2003,  4.6853],   # farm 16x16
    [ 0.6330,  0.9497,  1.4239,  2.1356,  3.2068,  4.7758],   # farm 22x22
    [ 0.6323,  0.9494,  1.4226,  2.1337,  3.2002,  4.7993],   # farm 32x32
]

# Wood, trees (used once Trees is bought)
WOOD_TREES = [
    #   speed 0   speed 1   speed 2   speed 3   speed 4   speed 5
    [ 0.4070,  0.3183,  0.4776,  0.0150,  0.0225,  0.0000],   # farm 1x1
    [ 2.1520,  2.6649,  1.8332,  1.6071,  2.4416,  1.5402],   # farm 1x3
    [ 3.3253,  5.2496,  4.9375,  4.3910,  5.8206,  5.6425],   # farm 3x3
    [ 3.3961,  5.4171,  8.6543,  8.7347,  9.8525, 10.9557],   # farm 4x4
    [ 3.6232,  5.2190,  7.5166, 12.2343, 18.3455, 20.4396],   # farm 6x6
    [ 3.5239,  5.3109,  7.6631, 11.9071, 17.5680, 26.3524],   # farm 8x8
    [ 3.5706,  5.3559,  7.9838, 11.7863, 17.4818, 26.2014],   # farm 12x12
    [ 3.6282,  5.4423,  8.1634, 12.2361, 18.1598, 27.0256],   # farm 16x16
    [ 3.6299,  5.4449,  8.1674, 12.2511, 17.8850, 27.1998],   # farm 22x22
    [ 3.6567,  5.4850,  8.2276, 12.3414, 18.5120, 27.3266],   # farm 32x32
]

# Carrots (used until Trees is bought)
CARROTS_NO_TREES = [
    #   speed 0   speed 1   speed 2   speed 3   speed 4   speed 5
    [ 0.0796,  0.0855,  0.0883,  0.0901,  0.0923,  0.0929],   # farm 1x1
    [ 0.1825,  0.2114,  0.2318,  0.2476,  0.2611,  0.2733],   # farm 1x3
    [ 0.2322,  0.3405,  0.4594,  0.5627,  0.6597,  0.7169],   # farm 3x3
    [ 0.2405,  0.3504,  0.5191,  0.7767,  1.0071,  1.1333],   # farm 4x4
    [ 0.2425,  0.3596,  0.5291,  0.7866,  1.1796,  1.7600],   # farm 6x6
    [ 0.2392,  0.3588,  0.5319,  0.7860,  1.1755,  1.7628],   # farm 8x8
    [ 0.2299,  0.3448,  0.5173,  0.7705,  1.1454,  1.7144],   # farm 12x12
    [ 0.2185,  0.3277,  0.4916,  0.7372,  1.0997,  1.6382],   # farm 16x16
    [ 0.1983,  0.2975,  0.4462,  0.6692,  1.0029,  1.5005],   # farm 22x22
    [ 0.1629,  0.2444,  0.3665,  0.5497,  0.8245,  1.2364],   # farm 32x32
]

# Carrots (used once Trees is bought)
CARROTS_TREES = [
    #   speed 0   speed 1   speed 2   speed 3   speed 4   speed 5
    [ 0.1073,  0.1149,  0.1172,  0.1210,  0.1236,  0.1239],   # farm 1x1
    [ 0.2497,  0.2913,  0.3180,  0.3472,  0.3693,  0.3909],   # farm 1x3
    [ 0.3278,  0.4938,  0.6151,  0.7753,  0.8949,  0.9690],   # farm 3x3
    [ 0.3400,  0.5052,  0.7605,  1.1037,  1.3191,  1.5220],   # farm 4x4
    [ 0.3488,  0.5099,  0.7592,  1.1310,  1.6912,  2.4659],   # farm 6x6
    [ 0.3419,  0.5107,  0.7473,  1.1252,  1.6797,  2.5185],   # farm 8x8
    [ 0.3281,  0.4920,  0.7381,  1.0910,  1.6320,  2.4473],   # farm 12x12
    [ 0.2960,  0.4439,  0.6659,  0.9995,  1.4860,  2.2319],   # farm 16x16
    [ 0.2628,  0.3942,  0.5912,  0.8866,  1.3271,  1.9857],   # farm 22x22
    [ 0.2034,  0.3050,  0.4575,  0.6862,  1.0291,  1.5425],   # farm 32x32
]

# Pumpkins
PUMPKINS = [
    #   speed 0   speed 1   speed 2   speed 3   speed 4   speed 5
    [ 0.0619,  0.0679,  0.0707,  0.0745,  0.0772,  0.0729],   # farm 1x1
    [ 0.1247,  0.1558,  0.1733,  0.1928,  0.2149,  0.2283],   # farm 1x3
    [ 0.2044,  0.3053,  0.3710,  0.4403,  0.5071,  0.5385],   # farm 3x3
    [ 0.2235,  0.3348,  0.4897,  0.7096,  0.8168,  0.8612],   # farm 4x4
    [ 0.2342,  0.3493,  0.5226,  0.8135,  1.1967,  1.6424],   # farm 6x6
    [ 0.2477,  0.3524,  0.5371,  0.8067,  1.1751,  1.8146],   # farm 8x8
    [ 0.2353,  0.3569,  0.5359,  0.7957,  1.1931,  1.7914],   # farm 12x12
    [ 0.2355,  0.3547,  0.5344,  0.7998,  1.1977,  1.7940],   # farm 16x16
    [ 0.2589,  0.3901,  0.5855,  0.8825,  1.3203,  1.9826],   # farm 22x22
    [ 0.2147,  0.3226,  0.4838,  0.7274,  1.0890,  1.6326],   # farm 32x32
]

# Cactus
CACTUS = [
    #   speed 0   speed 1   speed 2   speed 3   speed 4   speed 5
    [ 0.0262,  0.0301,  0.0324,  0.0345,  0.0350,  0.0357],   # farm 1x1
    [ 0.0536,  0.0666,  0.0783,  0.0924,  0.1027,  0.1115],   # farm 1x3
    [ 0.5729,  0.8432,  1.0917,  1.2616,  1.5375,  1.7381],   # farm 3x3
    [ 0.9460,  1.2770,  1.9911,  2.7639,  3.1919,  3.5435],   # farm 4x4
    [ 1.1769,  1.6754,  2.5349,  4.0495,  6.0453,  8.2197],   # farm 6x6
    [ 2.5218,  3.6086,  5.3679,  8.0345, 12.0396, 18.0464],   # farm 8x8
    [ 5.3643,  8.0908, 12.1348, 17.0022, 25.5329, 38.3106],   # farm 12x12
    [ 7.9359, 12.0294, 18.1080, 27.1110, 40.5637, 60.7935],   # farm 16x16
    [13.2912, 20.0008, 30.0393, 45.0522, 67.5857, 101.2872],   # farm 22x22
    [21.9658, 32.9892, 49.5570, 74.3832, 111.5633, 167.2255],   # farm 32x32
]

# Bones (0 below 4x4 because the script could not run there)
BONES = [
    #   speed 0   speed 1   speed 2   speed 3   speed 4   speed 5
    [ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000],   # farm 1x1
    [ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000],   # farm 1x3
    [ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000],   # farm 3x3
    [ 1.3896,  2.0924,  3.1408,  4.5310,  5.3501,  6.8522],   # farm 4x4
    [ 1.2369,  1.7321,  2.6204,  3.9145,  5.8760,  8.4090],   # farm 6x6
    [ 2.1120,  2.9719,  4.7170,  7.0823,  9.9817, 14.9746],   # farm 8x8
    [ 3.8355,  5.8686,  8.4013, 13.2038, 18.8447, 28.2603],   # farm 12x12
    [ 5.8097,  8.7399, 12.5974, 18.9121, 28.2696, 42.4569],   # farm 16x16
    [ 9.2408, 13.8837, 20.8412, 31.2950, 46.9036, 70.3222],   # farm 22x22
    [14.3026, 21.4815, 32.2573, 48.3944, 72.5873, 106.2126],   # farm 32x32
]

# Gold (0 below 3x3 for the same reason)
GOLD = [
    #   speed 0   speed 1   speed 2   speed 3   speed 4   speed 5
    [ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000],   # farm 1x1
    [ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000],   # farm 1x3
    [ 0.9703,  1.3217,  1.7334,  2.0758,  2.1545,  2.7442],   # farm 3x3
    [ 1.0684,  1.4112,  2.0829,  2.4746,  3.0829,  3.4937],   # farm 4x4
    [ 1.1554,  1.7332,  2.4633,  3.3738,  4.7791,  5.5351],   # farm 6x6
    [ 1.3430,  2.0144,  3.0217,  3.9632,  6.1105,  8.0182],   # farm 8x8
    [ 1.3822,  2.0733,  3.1101,  4.6488,  6.6242,  9.1230],   # farm 12x12
    [ 1.1315,  1.6973,  2.5460,  3.8189,  5.6807,  8.0516],   # farm 16x16
    [ 1.5633,  2.3449,  3.5174,  5.2762,  7.9141, 11.6608],   # farm 22x22
    [ 2.2370,  3.3554,  5.0332,  7.5500, 11.3249, 16.9874],   # farm 32x32
]

# Weird Substance (used under the assumption given by Jackson that the rate is half of the rate of wood)
WEIRD_SUBSTANCE = [[rate / 2 for rate in row] for row in WOOD_TREES]


RESOURCE_RATES = {
    "Hay": HAY,
    "Wood": WOOD_BUSHES,  # Replaced with WOOD_TREES when Trees is unlocked
    "Carrot": CARROTS_NO_TREES,
    "Pumpkin": PUMPKINS,
    "Cactus": CACTUS,
    "Bone": BONES,
    "Gold": GOLD,
    "Weird Substance": WEIRD_SUBSTANCE,
}

RESOURCE_RATES_WITH_TREES = {
    **RESOURCE_RATES,
    "Wood": WOOD_TREES,
    "Carrot": CARROTS_TREES,
}


def get_growth_budgets(
    current_inventory,
    farm_index,
    speed_index,
    period,
    trees_unlocked=False,
):
    """Return current inventory plus production over the chosen period."""
    if not 0 <= farm_index < 10:
        raise ValueError("farm_index must be between 0 and 9")
    if not 0 <= speed_index < 6:
        raise ValueError("speed_index must be between 0 and 5")
    if period < 0:
        raise ValueError("period cannot be negative")

    rates = RESOURCE_RATES_WITH_TREES if trees_unlocked else RESOURCE_RATES
    budgets = {}

    for resource, table in rates.items():
        current = current_inventory.get(resource, 0)
        growth_rate = table[farm_index][speed_index]
        budgets[resource] = current + growth_rate * period

    return budgets
