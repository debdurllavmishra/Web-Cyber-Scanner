async function scan() {
    const url = document.getElementById("url").value;

    const response = await fetch("http://127.0.0.1:5000/scan", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ url: url })
    });

    const data = await response.json();

    document.getElementById("result").innerText =
        JSON.stringify(data, null, 2);
}