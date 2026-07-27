import ee

def calculate_heat_stress(lst):

    heatstress = (
        lst.expression(
            "(lst >= 35) ? 1 : 0",
            {
                "lst": lst
            }
        )
        .selfMask()
        .rename("HeatStress")
    )

    return heatstress