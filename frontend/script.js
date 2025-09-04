document.addEventListener("DOMContentLoaded", () => {
  const container = document.getElementById("quiz-container");
  const submitBtn = document.getElementById("submitBtn");

  let questions = [];

  fetch("http://127.0.0.1:5000/get_questions")
    .then(response => response.json())
    .then(data => {
      questions = data;
      container.innerHTML = "";

      data.forEach((q, index) => {
        let questionHTML = `
          <div class="question-block">
            <p><b>Q${index + 1}:</b> ${q.text}</p>
            ${q.options.map(opt => `
              <label>
                <input type="radio" name="q${index}" value="${opt}">
                ${opt}
              </label><br>
            `).join("")}
          </div>
        `;
        container.innerHTML += questionHTML;
      });
    })
    .catch(error => console.error("Error fetching questions:", error));

  submitBtn.addEventListener("click", () => {
    let score = 0;

    questions.forEach((q, index) => {
      const selected = document.querySelector(`input[name="q${index}"]:checked`);
      if (selected && selected.value === q.answer) {
        score++;
      }
    });

    // save score in localStorage
    localStorage.setItem("quizScore", score);
    localStorage.setItem("quizTotal", questions.length);

    // redirect to result page
    window.location.href = "result.html";
  });
});
