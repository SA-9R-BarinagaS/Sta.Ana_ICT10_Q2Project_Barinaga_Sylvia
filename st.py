from pyscript import document


non_metals = {
    "H": ("Hydrogen", 1, 1.008),
    "C": ("Carbon", 6, 12.011),
    "N": ("Nitrogen", 7, 14.007),
    "O": ("Oxygen", 8, 15.999),
    "F": ("Fluorine", 9, 18.998),
    "P": ("Phosphorus", 15, 30.974),
    "S": ("Sulfur", 16, 32.06),
    "Cl": ("Chlorine", 17, 35.45),
    "Se": ("Selenium", 34, 78.971),
    "Br": ("Bromine", 35, 79.904),
    "I": ("Iodine", 53, 126.904),
    "He": ("Helium", 2, 4.003),
    "Ne": ("Neon", 10, 20.180),
    "Ar": ("Argon", 18, 39.948),
    "Kr": ("Krypton", 36, 83.798),
    "Xe": ("Xenon", 54, 131.293),
    "Rn": ("Radon", 86, 222.000)
}


def element_checker(e):
  
    document.getElementById("result").innerHTML = ""

 
    element = document.getElementById("element_name").value.strip().title()

   
    result = non_metals.get(element)

 
    if result is None:
        document.getElementById("result").innerHTML = f"""
            <div class="alert alert-danger mb-0">
                <b>Element not found!</b><br>
                "{element}" does not exist in the non-metals list.
                <br><small>Please enter a valid non-metal symbol.</small>
            </div>
        """
        return

    # Display the element information
    document.getElementById("result").innerHTML = f"""
        <div class="element-result">
            <div class="result-title">Element Information</div>

            <p>
                <b>Symbol:</b> {element}
            </p>

            <p>
                <b>Element:</b> {result[0]}
            </p>

            <p>
                <b>Atomic Number:</b> {result[1]}
            </p>

            <p>
                <b>Atomic Mass:</b> {result[2]}
            </p>
        </div>
    """