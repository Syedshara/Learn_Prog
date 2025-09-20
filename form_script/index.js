(function () {
  // --- YOUR UPDATED INFORMATION ---

  const myData = {
    registerNumber: "2022115103",
    fullName: "Syed Sharaafeth Hassan S",
    degree: "B.Tech",
    branch: "Information Technology",
    cgpa: "8.4",
    arrears: "0",
    email: "2022115103@student.annauniv.edu",
    personalEmail: "syedsharashree@gmail.com",
    collegeEmail: "2022115103@student.annauniv.edu",
    gender: "Male",
    phone: "9677773688",
    graduateYear: "2026",
    nationality: "Indian",
    college: "CEG, Anna University",
  };

  // -------------------------------------------

  console.log("Starting autofill script with updated data...");

  // --- REGEX PATTERNS FOR FIELD MATCHING ---
  const fieldPatterns = {
    registerNumber: /(register|reg\.?\s?no|registration)/i,
    fullName: /name/i,
    college: /college/i,
    cgpa: /cgpa/i,
    arrears: /arrear/i,
    nationality: /nationality/i,
    personalEmail: /personal\s?email/i,
    collegeEmail: /college\s?email/i,
    email: /email/i, // Generic fallback
    phone: /(phone|mobile|contact)/i,
    degree: /degree/i,
    branch: /(branch|department)/i,
    gender: /gender/i,
    graduateYear: /(graduate|graduation|passing)\s?year/i,
  };
  // --------------------------------------------

  /**
   * Finds and fills input fields and radio buttons on the Google Form.
   */
  function fillForm() {
    const allQuestions = document.querySelectorAll('div[role="listitem"]');

    if (allQuestions.length === 0) {
      console.warn(
        "No form questions found. The script might have run too early. Try running it again."
      );
      return;
    }

    allQuestions.forEach((question) => {
      const labelElement = question.querySelector(
        'span:not([aria-hidden="true"])'
      );
      if (!labelElement) return;

      const labelText = labelElement.textContent.trim().toLowerCase();

      // --- Logic for Text Input Fields ---
      const inputElement = question.querySelector(
        'input[type="text"], input[type="email"], input[type="url"], textarea'
      );
      if (inputElement) {
        let valueToFill = null;

        if (fieldPatterns.registerNumber.test(labelText)) {
          valueToFill = myData.registerNumber;
        } else if (
          fieldPatterns.fullName.test(labelText) &&
          !labelText.includes("college")
        ) {
          valueToFill = myData.fullName;
        } else if (fieldPatterns.cgpa.test(labelText)) {
          valueToFill = myData.cgpa;
        } else if (fieldPatterns.arrears.test(labelText)) {
          valueToFill = myData.arrears;
        } else if (fieldPatterns.nationality.test(labelText)) {
          valueToFill = myData.nationality;
        } else if (fieldPatterns.personalEmail.test(labelText)) {
          valueToFill = myData.personalEmail;
        } else if (
          fieldPatterns.collegeEmail.test(labelText) ||
          fieldPatterns.email.test(labelText)
        ) {
          valueToFill = myData.collegeEmail; // Use college email for "college" or generic "email"
        } else if (fieldPatterns.phone.test(labelText)) {
          valueToFill = myData.phone;
        }

        if (valueToFill) {
          console.log(
            `Found text field "${labelElement.textContent.trim()}", filling value.`
          );
          inputElement.value = valueToFill;
          inputElement.dispatchEvent(new Event("input", { bubbles: true }));
          inputElement.dispatchEvent(new Event("change", { bubbles: true }));
        }
      }

      // --- Logic for Radio Button Fields ---
      const radioOptions = question.querySelectorAll('div[role="radio"]');
      if (radioOptions.length > 0) {
        let optionToSelect = null;

        if (fieldPatterns.degree.test(labelText)) {
          optionToSelect = myData.degree;
        } else if (fieldPatterns.branch.test(labelText)) {
          optionToSelect = myData.branch;
        } else if (fieldPatterns.college.test(labelText)) {
          optionToSelect = myData.college;
        } else if (fieldPatterns.nationality.test(labelText)) {
          optionToSelect = myData.nationality;
        } else if (fieldPatterns.arrears.test(labelText)) {
          optionToSelect = "No"; // If arrears is a radio, select "No"
        } else if (fieldPatterns.gender.test(labelText)) {
          optionToSelect = myData.gender;
        } else if (fieldPatterns.graduateYear.test(labelText)) {
          optionToSelect = myData.graduateYear;
        }

        if (optionToSelect) {
          const correctOption = question.querySelector(
            `div[role="radio"][data-value="${optionToSelect}"]`
          );

          if (correctOption) {
            console.log(
              `Found radio field "${labelElement.textContent.trim()}", selecting "${optionToSelect}".`
            );
            correctOption.click();
          } else {
            console.warn(
              `Could not find option "${optionToSelect}" for question "${labelElement.textContent.trim()}". Check for typos or mismatches.`
            );
          }
        }
      }
    });

    console.log("Autofill script finished!");
  }

  // A small delay to ensure the form has fully loaded.
  setTimeout(fillForm, 500);
})();
