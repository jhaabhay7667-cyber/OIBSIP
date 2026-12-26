function convertTemp() {
    const input = document.getElementById("temp-input").value;
    const from = document.getElementById("from-unit").value;
    const to = document.getElementById("to-unit").value;
    const resultEl = document.getElementById("result");
    const formulaEl = document.getElementById("formula");
    const errorEl = document.getElementById("error-msg");

    if (input === "") {
        resultEl.textContent = "Enter a value to convert";
        formulaEl.textContent = "";
        errorEl.textContent = "";
        return;
    }

    const temp = parseFloat(input);

    if(isNaN(temp)) {
        errorEl.textContent = "Please enter a valid number";
        resultEl.textContent = "";
        formulaEl.textContent = "";
        return;
    }

    if ((from === "celsius" && temp < -273.15) ||
(from === "fahrenheit" && temp < -459.67) ||
(from === "kelvin" && temp < 0)) {
    errorEl.textContent = "Error, Temperature cannot be below absolute zero.";
    resultEl.textContent = "";
    formulaEl.textContent = "";
    return;
}

errorEl.textContent = "";

let celsius;
if (from === "celsius") {
    celsius = temp;
} else if (from === "fahrenheit") {
    celsius = (temp - 32) * 5 / 9;
} else if (from === "kelvin") {
    celsius = temp - 273.15;
}

let result;
let formula = "";
if (to === "celsius") {
    result = celsius;
    formula = "Result in celsius";
} else if (to === "fahrenheit") {
    result = (celsius * 9 / 5) + 32;
    formula = `Formula: ${celsius.toFixed(2)} * 9/5 + 32`;
} else if (to === "kelvin") {
    result = celsius + 273.15;
    formula = `Formula: ${celsius.toFixed(2)} + 273.15`;
}

if (from === to) {
    result = temp;
    formula = "Same unit selected, no conversion needed";
}

let symbol = "";
if (to === "celsius") symbol = "°C";
if (to === "fahrenheit") symbol = "°F";
if (to === "kelvin") symbol = "K";

resultEl.textContent = `${result.toFixed(2)} ${symbol}`;
formulaEl.textContent = formula;

if (celsius < 10) {
    document.body.style.backgroundColor = "#dbeafe";
} else if (celsius >= 10 && celsius <= 30) {
    document.body.style.backgroundColor = "#dcfce7";
} else {
    document.body.style.backgroundColor = "#fee2e2";
}
}

function setExample(value, from, to) {
    document.getElementById("temp-input").value = value;
    document.getElementById("from-unit").value = from;
    document.getElementById("to-unit").value = to;
    convertTemp();
}

function clearAll() {
    document.getElementById("temp-input").value = "";
    document.getElementById("result").textContent = "Enter a value to convert";
    document.getElementById("formula").textContent = "";
    document.getElementById("error-msg").textContent = "";
    document.body.style.backgroundColor = "#e0f2fe";
}