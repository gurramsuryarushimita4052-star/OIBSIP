def calculate_bmi(weight, height):
    """
    Calculate BMI using weight in kilograms
    and height in centimeters.
    """

    if weight <= 0:
        raise ValueError("Weight must be greater than zero.")

    if height <= 0:
        raise ValueError("Height must be greater than zero.")

    height_meters = height / 100

    bmi = weight / (height_meters ** 2)

    return round(bmi, 2)


def get_bmi_category(bmi):
    """Identify BMI category using standard adult BMI ranges."""

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal Weight"

    elif bmi < 30:
        return "Overweight"

    else:
        return "Obese"


def get_health_suggestion(category):
    """Provide general health suggestions."""

    suggestions = {
        "Underweight":
            "Consider balanced nutrition and consult a healthcare professional if needed.",

        "Normal Weight":
            "Maintain balanced nutrition, regular physical activity and healthy habits.",

        "Overweight":
            "Consider sustainable lifestyle changes and seek professional guidance if needed.",

        "Obese":
            "Consider discussing personalized health guidance with a healthcare professional."
    }

    return suggestions.get(
        category,
        "Please calculate your BMI first."
    )


def validate_inputs(name, age, height, weight):
    """Validate user input before BMI calculation."""

    if not name.strip():
        raise ValueError("Please enter your name.")

    if not age.isdigit() or not 2 <= int(age) <= 120:
        raise ValueError("Please enter a valid age between 2 and 120.")

    try:
        height = float(height)
        weight = float(weight)
    except ValueError:
        raise ValueError("Height and weight must be numbers.")

    if not 50 <= height <= 250:
        raise ValueError("Height must be between 50 and 250 cm.")

    if not 2 <= weight <= 500:
        raise ValueError("Weight must be between 2 and 500 kg.")

    return True