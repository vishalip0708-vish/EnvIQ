import { useState, useEffect } from "react";
import "./AIChatbot.css";
import API from "../services/api";

export default function AIChatbot({
  analysis,
  rootCause,
  affectedPopulation,
  coolingRecommendation,
}) {

  // ==================================================
  // User Types
  // ==================================================

  const USER_TYPES = [
    "Resident",
    "Urban Planner & Policy Maker",
    "Industry Representative",
  ];

  // ==================================================
  // States
  // ==================================================

  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const [step, setStep] = useState("userType");

  const [userType, setUserType] = useState("");

  const [questions, setQuestions] = useState([]);

  const [currentQuestion, setCurrentQuestion] = useState(0);

  const [answers, setAnswers] = useState({});

  // ==================================================
  // Welcome Message
  // ==================================================

  useEffect(() => {

    setMessages([
      {
        sender: "bot",
        text:
`👋 Welcome to EnvIQ AI

I will provide personalized urban cooling recommendations.

Please choose your user type.

1. Resident

2. Urban Planner & Policy Maker

3. Industry Representative`
      }
    ]);

  }, []);

  // ==================================================
  // Helper Function
  // ==================================================

  const formatQuestion = (question) => {

    return `${question.question}

Choose one of the following:

${question.options
  .map((option, index) => `${index + 1}. ${option}`)
  .join("\n")}`;

  };

  // ==================================================
  // Send Message
  // ==================================================

  const sendMessage = async () => {

    if (!input.trim()) return;

    const value = input.trim();

    // Add User Message

    setMessages(prev => [
      ...prev,
      {
        sender: "user",
        text: value
      }
    ]);

    // ==================================================
    // STEP 1
    // User Type Selection
    // ==================================================

    if (step === "userType") {

      let selectedType = "";

      if (
        value === "1" ||
        value.toLowerCase() === "resident"
      ) {

        selectedType = USER_TYPES[0];

      }

      else if (
        value === "2" ||
        value.toLowerCase().includes("urban")
      ) {

        selectedType = USER_TYPES[1];

      }

      else if (
        value === "3" ||
        value.toLowerCase().includes("industry")
      ) {

        selectedType = USER_TYPES[2];

      }

      else {

        setMessages(prev => [
          ...prev,
          {
            sender: "bot",
            text:
`❌ Invalid option.

Please enter:

1

2

or

3`
          }
        ]);

        setInput("");
        return;

      }

      setUserType(selectedType);

      setLoading(true);

      try {

        const response = await API.post("/chat", {
          action: "questions",
          userType: selectedType,
        });

        const receivedQuestions = response.data.questions;

        console.log(receivedQuestions);

        setQuestions(receivedQuestions);

        setCurrentQuestion(0);

        setStep("questions");

        setMessages(prev => [
          ...prev,
          {
            sender: "bot",
            text:
`✅ User Type Selected

${selectedType}

Let's begin.

${formatQuestion(receivedQuestions[0])}`
          }
        ]);

      }

      catch (error) {

        console.error(error);

        setMessages(prev => [
          ...prev,
          {
            sender: "bot",
            text: "❌ Unable to load questionnaire."
          }
        ]);

      }

      finally {

        setLoading(false);

      }

      setInput("");

      return;

    }

    // Remaining sendMessage() logic continues in Part 2...
        // ==================================================
    // STEP 2
    // Dynamic Questions
    // ==================================================

    if (step === "questions") {

      const current = questions[currentQuestion];

      // ----------------------------------------------
      // Accept either:
      // 1
      // or
      // Full option text
      // ----------------------------------------------

      let finalAnswer = value;

      const optionNumber = parseInt(value);

      if (
        !isNaN(optionNumber) &&
        optionNumber >= 1 &&
        optionNumber <= current.options.length
      ) {
        finalAnswer = current.options[optionNumber - 1];
      }

      // ----------------------------------------------
      // Save Answer using KEY
      // ----------------------------------------------

      const updatedAnswers = {
        ...answers,
        [current.key]: finalAnswer,
      };

      setAnswers(updatedAnswers);

      // ----------------------------------------------
      // More Questions Remaining
      // ----------------------------------------------

      if (currentQuestion < questions.length - 1) {

        const nextQuestion = currentQuestion + 1;

        setCurrentQuestion(nextQuestion);

        setMessages(prev => [
          ...prev,
          {
            sender: "bot",
            text: formatQuestion(
              questions[nextQuestion]
            )
          }
        ]);

        setInput("");

        return;

      }

      // ==================================================
      // All Questions Completed
      // ==================================================

      setLoading(true);

      setMessages(prev => [
        ...prev,
        {
          sender: "bot",
          text:
`🧠 Analyzing your responses...

Generating personalized cooling recommendations...`
        }
      ]);

      try {

        const response = await API.post("/chat", {

          action: "recommend",

          userType,

          answers: updatedAnswers,

          analysis,

          rootCause,

          affectedPopulation,

          coolingRecommendation,

        });

        const result = response.data.result;

        let recommendationText = "";

        recommendationText += `🏆 ${result.title}\n\n`;

        recommendationText += `🔥 Heat Score : ${result.heatScore}\n`;

        recommendationText += `🌡 Average LST : ${result.averageLST} °C\n`;

        recommendationText += `🧠 Primary Cause : ${result.primaryCause}\n`;

        recommendationText += `❄ Expected Cooling : ${result.expectedCooling}\n`;

        recommendationText += `⏳ Implementation : ${result.implementationTime}\n`;

        recommendationText += `⭐ Priority : ${result.priority}\n\n`;

        recommendationText += "✅ Personalized Cooling Recommendations\n\n";

        result.recommendations.forEach((item) => {

          recommendationText += `• ${item}\n`;

        });

        setMessages(prev => [
          ...prev,
          {
            sender: "bot",
            text: recommendationText
          }
        ]);

        setStep("completed");

      }

      catch (error) {

        console.error(error);

        setMessages(prev => [
          ...prev,
          {
            sender: "bot",
            text:
"❌ Unable to generate personalized recommendation."
          }
        ]);

      }

      finally {

        setLoading(false);

      }

      setInput("");

      return;

    }

  };
    // ==================================================
  // UI
  // ==================================================

  return (

    <div className="ai-chatbot">

      <h2>🤖 EnvIQ AI Urban Cooling Assistant</h2>

      {userType && (

        <div className="user-type-banner">

          <strong>Current User:</strong> {userType}

        </div>

      )}

      <div className="chat-window">

        {messages.map((msg, index) => (

          <div
            key={index}
            className={
              msg.sender === "user"
                ? "user-msg"
                : "bot-msg"
            }
          >

            {msg.text.split("\n").map((line, i) => (

              <div key={i}>{line}</div>

            ))}

          </div>

        ))}

        {loading && (

          <div className="bot-msg">

            ⏳ EnvIQ AI is analyzing...

          </div>

        )}

      </div>

      {step !== "completed" && (

        <div className="chat-input">

          <input
            type="text"
            placeholder="Type your answer..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {

              if (e.key === "Enter") {

                sendMessage();

              }

            }}
          />

          <button
            onClick={sendMessage}
            disabled={loading}
          >

            Send

          </button>

        </div>

      )}

      {step === "completed" && (

        <div className="chat-completed">

          <h3>

            ✅ Personalized Cooling Recommendation Generated

          </h3>

          <p>

            Thank you for using the
            <strong> EnvIQ AI Urban Cooling Assistant.</strong>

          </p>

          <button
            onClick={() => {

              setMessages([
                {
                  sender: "bot",
                  text:
`👋 Welcome to EnvIQ AI

Please choose your user type.

1. Resident

2. Urban Planner & Policy Maker

3. Industry Representative`
                }
              ]);

              setInput("");
              setLoading(false);

              setStep("userType");

              setUserType("");

              setQuestions([]);

              setCurrentQuestion(0);

              setAnswers({});

            }}
          >

            🔄 Start New Consultation

          </button>

        </div>

      )}

    </div>

  );

}