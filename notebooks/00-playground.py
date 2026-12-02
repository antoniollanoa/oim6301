import marimo

__generated_with = "0.24.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 🥗 **Calorie Intake Tracker**
    """)
    return


@app.cell
def _():
    #Cheese string + berries
    breakfast = 150+100
    breakfast
    return (breakfast,)


@app.cell
def _():
    #Apple or pear
    snack_1 = 100
    snack_1
    return (snack_1,)


@app.cell
def _():
    #Sirloin, chicken breast, salmon or eggs
    lunch = 1000
    lunch
    return (lunch,)


@app.cell
def _():
    #Pea chocolate protein
    postworkout = 160
    postworkout
    return (postworkout,)


@app.cell
def _():
    #Varied nuts
    snack_2 = 150
    snack_2
    return (snack_2,)


@app.cell
def _():
    #Greek yogurt + berries + honey
    dinner = 150+100+120
    dinner
    return (dinner,)


@app.cell
def _(breakfast, dinner, lunch, postworkout, snack_1, snack_2):
    total_calorie_intake = breakfast + snack_1 + lunch + postworkout + snack_2 + dinner
    total_calorie_intake
    return (total_calorie_intake,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # TDEE
    """)
    return


@app.cell
def _(mo):
    age = mo.ui.number(value=32, label="Age")
    weight = mo.ui.number(value=88, label="Weight (kg)")
    height = mo.ui.number(value=175, label="Height (cm)")

    sex = mo.ui.dropdown(
        options=["Male", "Female"],
        value="Male",
        label="Sex"
    )

    activity = mo.ui.dropdown(
        options={
            "Sedentary": 1.2,
            "Lightly active": 1.375,
            "Moderately active": 1.55,
            "Very active": 1.725,
            "Extra active": 1.9
        },
        value="Moderately active",
        label="Activity Level"
    )

    mo.vstack([age, weight, height, sex, activity])
    return activity, age, height, sex, weight


@app.cell
def _(activity, age, height, mo, sex, weight):
    # Basal Metabolic Rate (BMR)
    if sex.value == "Male":
        bmr = 10 * weight.value + 6.25 * height.value - 5 * age.value + 5
    else:
        bmr = 10 * weight.value + 6.25 * height.value - 5 * age.value - 161

    # Total Daily Energy Expenditure (TDEE)
    tdee = bmr * activity.value

    # Calories for different goals
    weight_loss = tdee - 500
    maintenance = tdee
    weight_gain = tdee + 300

    mo.md(f"""
    ## Your Daily Calorie Needs

    **BMR:** {bmr:.0f} kcal/day

    **TDEE:** {tdee:.0f} kcal/day

    - **Weight Loss:** {weight_loss:.0f} kcal/day
    - **Maintenance:** {maintenance:.0f} kcal/day
    - **Muscle Gain:** {weight_gain:.0f} kcal/day
    """)
    return


@app.cell
def _():
    TDEE = 2782
    TDEE
    return (TDEE,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Calorie Deficit
    """)
    return


@app.cell
def _(TDEE, total_calorie_intake):
    calorie_deficit = TDEE - total_calorie_intake
    calorie_deficit
    return


@app.cell
def _(TDEE, total_calorie_intake):
    percentage = round(total_calorie_intake / TDEE * 100) 
    print(f"{percentage}%")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---------------------------------------------------------------------------------------------------------------------------------------
    """)
    return


if __name__ == "__main__":
    app.run()
