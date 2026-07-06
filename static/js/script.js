/* ==========================================================================
   EduGenie Client-Side Scripts
   Vanilla JavaScript for animations, AJAX, form validations, and interactivity
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    initScrollEffects();
    
    // Page-specific initializers based on present DOM elements
    if (document.getElementById('chat-form')) initChat();
    if (document.getElementById('quiz-form')) initQuiz();
    if (document.getElementById('summarize-form')) initSummarize();
    if (document.getElementById('roadmap-form')) initRoadmap();
});

/* ==========================================================================
   Navigation & Scroll Effects
   ========================================================================== */
function initNavigation() {
    const navToggle = document.getElementById('nav-toggle');
    const navMenu = document.getElementById('nav-menu');
    const navLinks = document.querySelectorAll('.nav-link');
    
    if (navToggle && navMenu) {
        navToggle.addEventListener('click', () => {
            const expanded = navToggle.getAttribute('aria-expanded') === 'true';
            navToggle.setAttribute('aria-expanded', !expanded);
            navToggle.classList.toggle('active');
            navMenu.classList.toggle('show');
        });
    }
    
    // Close mobile menu when a link is clicked
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (navMenu.classList.contains('show')) {
                navToggle.setAttribute('aria-expanded', 'false');
                navToggle.classList.remove('active');
                navMenu.classList.remove('show');
            }
        });
    });
}

function initScrollEffects() {
    const navbar = document.getElementById('navbar');
    
    window.addEventListener('scroll', () => {
        if (window.scrollY > 20) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });
}

/* ==========================================================================
   Helper Utilities
   ========================================================================== */
function toggleLoading(isLoading, spinnerId, submitBtnId, outputId) {
    const spinner = document.getElementById(spinnerId);
    const submitBtn = document.getElementById(submitBtnId);
    const outputContainer = document.getElementById(outputId);
    
    if (isLoading) {
        if (spinner) spinner.style.display = 'flex';
        if (submitBtn) submitBtn.disabled = true;
        if (outputContainer) outputContainer.classList.remove('active');
    } else {
        if (spinner) spinner.style.display = 'none';
        if (submitBtn) submitBtn.disabled = false;
        if (outputContainer) outputContainer.classList.add('active');
    }
}

/* ==========================================================================
   1. Ask AI (Chat) Page
   ========================================================================== */
function initChat() {
    const chatForm = document.getElementById('chat-form');
    const questionInput = document.getElementById('question');
    const outputContainer = document.getElementById('chat-output');
    const userQuestionEl = document.getElementById('user-question');
    const aiAnswerEl = document.getElementById('ai-answer');
    
    chatForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const questionText = questionInput.value.trim();
        if (!questionText) {
            alert('Please enter a valid question first!');
            return;
        }
        
        toggleLoading(true, 'chat-spinner', 'chat-submit', 'chat-output');
        
        fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ question: questionText })
        })
        .then(response => {
            if (!response.ok) throw new Error('Network response error');
            return response.json();
        })
        .then(data => {
            // Render results
            userQuestionEl.textContent = `Question: "${data.question}"`;
            
            // Format some basic HTML styling (like replacing code tags)
            let formattedAnswer = data.answer;
            aiAnswerEl.innerHTML = formattedAnswer;
            
            toggleLoading(false, 'chat-spinner', 'chat-submit', 'chat-output');
            
            // Smooth scroll to output
            outputContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        })
        .catch(error => {
            console.error('Error fetching AI answer:', error);
            toggleLoading(false, 'chat-spinner', 'chat-submit', 'chat-output');
            aiAnswerEl.innerHTML = '<span style="color: var(--error);">Failed to fetch answer. Please try again.</span>';
        });
    });
}

/* ==========================================================================
   2. Quiz Generator Page
   ========================================================================== */
function initQuiz() {
    const quizForm = document.getElementById('quiz-form');
    const topicInput = document.getElementById('topic');
    const qCountInput = document.getElementById('num_questions');
    const quizQuestionsContainer = document.getElementById('quiz-questions-container');
    const quizOutput = document.getElementById('quiz-output');
    const quizScoreBadge = document.getElementById('quiz-score-badge');
    const submitAnswersBtn = document.getElementById('submit-answers-btn');
    
    let generatedQuestions = [];
    
    quizForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const topic = topicInput.value.trim();
        const numQ = parseInt(qCountInput.value) || 3;
        
        if (!topic) {
            alert('Please enter a topic for the quiz!');
            return;
        }
        
        toggleLoading(true, 'quiz-spinner', 'quiz-submit', 'quiz-output');
        
        fetch('/quiz', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ topic: topic, num_questions: numQ })
        })
        .then(response => {
            if (!response.ok) throw new Error('Quiz retrieval error');
            return response.json();
        })
        .then(data => {
            generatedQuestions = data.questions;
            renderQuiz(generatedQuestions);
            toggleLoading(false, 'quiz-spinner', 'quiz-submit', 'quiz-output');
            quizOutput.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        })
        .catch(error => {
            console.error('Error fetching quiz:', error);
            toggleLoading(false, 'quiz-spinner', 'quiz-submit', 'quiz-output');
            quizQuestionsContainer.innerHTML = '<p class="text-center" style="color: var(--error);">Error generating quiz questions. Please try again.</p>';
        });
    });

    function renderQuiz(questions) {
        quizQuestionsContainer.innerHTML = '';
        quizScoreBadge.style.display = 'none';
        submitAnswersBtn.disabled = false;
        submitAnswersBtn.style.display = 'inline-flex';
        
        if (questions.length === 0) {
            quizQuestionsContainer.innerHTML = '<p>No questions generated.</p>';
            return;
        }
        
        questions.forEach((q, qIdx) => {
            const questionCard = document.createElement('div');
            questionCard.className = 'quiz-question-card';
            questionCard.dataset.questionIndex = qIdx;
            
            const questionText = document.createElement('div');
            questionText.className = 'quiz-question-text';
            questionText.innerHTML = `<span class="quiz-question-num">Q${qIdx + 1}.</span> ${q.question}`;
            questionCard.appendChild(questionText);
            
            const optionsList = document.createElement('div');
            optionsList.className = 'quiz-options-list';
            
            q.options.forEach((opt) => {
                const optBtn = document.createElement('button');
                optBtn.type = 'button';
                optBtn.className = 'quiz-option-btn';
                optBtn.textContent = opt;
                optBtn.dataset.option = opt;
                
                optBtn.addEventListener('click', () => {
                    // Remove 'selected' from other options in this question
                    const siblings = optionsList.querySelectorAll('.quiz-option-btn');
                    siblings.forEach(sib => sib.classList.remove('selected'));
                    optBtn.classList.add('selected');
                });
                
                optionsList.appendChild(optBtn);
            });
            
            questionCard.appendChild(optionsList);
            
            // Add hidden explanation node
            const explanationNode = document.createElement('div');
            explanationNode.className = 'quiz-explanation';
            explanationNode.innerHTML = `<strong>Explanation:</strong> ${q.explanation}`;
            questionCard.appendChild(explanationNode);
            
            quizQuestionsContainer.appendChild(questionCard);
        });
    }
    
    // Grading logic
    submitAnswersBtn.addEventListener('click', () => {
        const questionCards = quizQuestionsContainer.querySelectorAll('.quiz-question-card');
        let score = 0;
        let allAnswered = true;
        
        // Check if all questions are answered
        questionCards.forEach((card) => {
            const selected = card.querySelector('.quiz-option-btn.selected');
            if (!selected) {
                allAnswered = false;
            }
        });
        
        if (!allAnswered) {
            if (!confirm('You have unanswered questions. Do you want to submit anyway?')) {
                return;
            }
        }
        
        questionCards.forEach((card, idx) => {
            const correctText = generatedQuestions[idx].answer;
            const selectedBtn = card.querySelector('.quiz-option-btn.selected');
            const allBtns = card.querySelectorAll('.quiz-option-btn');
            const explanation = card.querySelector('.quiz-explanation');
            
            allBtns.forEach((btn) => {
                btn.disabled = true; // Disable further edits
                
                // Show correct answer in green
                if (btn.dataset.option === correctText) {
                    btn.classList.add('correct');
                }
                
                // If user selected incorrect answer, show in red
                if (selectedBtn && selectedBtn === btn && btn.dataset.option !== correctText) {
                    btn.classList.add('incorrect');
                }
            });
            
            // Increment score if selection was correct
            if (selectedBtn && selectedBtn.dataset.option === correctText) {
                score++;
            }
            
            // Show explanation
            if (explanation) explanation.classList.add('show');
        });
        
        // Show Score Badge
        quizScoreBadge.textContent = `Score: ${score} / ${generatedQuestions.length}`;
        quizScoreBadge.style.display = 'inline-flex';
        submitAnswersBtn.style.display = 'none';
        
        quizScoreBadge.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
}

/* ==========================================================================
   3. Summarizer Page
   ========================================================================== */
function initSummarize() {
    const summarizeForm = document.getElementById('summarize-form');
    const textInput = document.getElementById('text');
    const outputContainer = document.getElementById('summarize-output');
    const summaryTextEl = document.getElementById('summary-text');
    const summaryBulletsEl = document.getElementById('summary-bullets-list');
    
    // Stats elements
    const origCountEl = document.getElementById('orig-count');
    const sumCountEl = document.getElementById('sum-count');
    const reductionEl = document.getElementById('reduction-pct');
    
    // Character Counter progress
    const charProgress = document.getElementById('char-progress');
    const charCountLabel = document.getElementById('char-count-label');
    const maxChars = parseInt(textInput.getAttribute('maxlength')) || 5000;
    
    // Character count listener
    textInput.addEventListener('input', () => {
        const length = textInput.value.length;
        charCountLabel.textContent = `${length} / ${maxChars} characters`;
        
        const percentage = (length / maxChars) * 100;
        charProgress.style.width = `${percentage}%`;
    });
    
    summarizeForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const rawText = textInput.value.trim();
        const wordCount = rawText.split(/\s+/).filter(w => w.length > 0).length;
        
        if (wordCount < 15) {
            alert('Please paste at least 15 words to get a summary!');
            return;
        }
        
        toggleLoading(true, 'summarize-spinner', 'summarize-submit', 'summarize-output');
        
        fetch('/summarize', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: rawText })
        })
        .then(response => {
            if (!response.ok) throw new Error('Summarization api error');
            return response.json();
        })
        .then(data => {
            summaryTextEl.textContent = data.summary;
            
            // Render bullets
            summaryBulletsEl.innerHTML = '';
            data.bullets.forEach(bullet => {
                const li = document.createElement('li');
                li.textContent = bullet;
                summaryBulletsEl.appendChild(li);
            });
            
            // Set Stats
            origCountEl.textContent = data.original_count;
            sumCountEl.textContent = data.summary_count;
            reductionEl.textContent = data.reduction;
            
            toggleLoading(false, 'summarize-spinner', 'summarize-submit', 'summarize-output');
            outputContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        })
        .catch(error => {
            console.error('Error fetching summary:', error);
            toggleLoading(false, 'summarize-spinner', 'summarize-submit', 'summarize-output');
            summaryTextEl.innerHTML = '<span style="color: var(--error);">Error generating summary. Please try again.</span>';
        });
    });
}

/* ==========================================================================
   4. Learning Roadmap Page
   ========================================================================== */
function initRoadmap() {
    const roadmapForm = document.getElementById('roadmap-form');
    const topicInput = document.getElementById('topic');
    const outputContainer = document.getElementById('roadmap-output');
    const timelineContainer = document.getElementById('timeline-container');
    const topicTitleEl = document.getElementById('roadmap-topic-title');
    
    roadmapForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const topic = topicInput.value.trim();
        if (!topic) {
            alert('Please enter a topic to map out!');
            return;
        }
        
        toggleLoading(true, 'roadmap-spinner', 'roadmap-submit', 'roadmap-output');
        
        fetch('/roadmap', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ topic: topic })
        })
        .then(response => {
            if (!response.ok) throw new Error('Roadmap API error');
            return response.json();
        })
        .then(data => {
            topicTitleEl.textContent = `Learning Roadmap for ${data.topic}`;
            renderTimeline(data);
            toggleLoading(false, 'roadmap-spinner', 'roadmap-submit', 'roadmap-output');
            outputContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        })
        .catch(error => {
            console.error('Error generating roadmap:', error);
            toggleLoading(false, 'roadmap-spinner', 'roadmap-submit', 'roadmap-output');
            timelineContainer.innerHTML = '<p style="color: var(--error); text-align: center;">Error generating roadmap. Please try again.</p>';
        });
    });
    
    function renderTimeline(data) {
        timelineContainer.innerHTML = '';
        
        const phases = ['beginner', 'intermediate', 'advanced'];
        
        phases.forEach((phase, phaseIdx) => {
            const phaseItems = data[phase];
            if (!phaseItems || phaseItems.length === 0) return;
            
            const timelineItem = document.createElement('div');
            timelineItem.className = 'timeline-item';
            
            // Create circular node indicator
            const badge = document.createElement('div');
            badge.className = 'timeline-badge';
            
            const pulse = document.createElement('div');
            pulse.className = 'timeline-badge-pulse';
            badge.appendChild(pulse);
            
            // Mini SVG icon inside badge based on level
            const iconSvg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
            iconSvg.setAttribute('class', 'timeline-badge-icon');
            iconSvg.setAttribute('viewBox', '0 0 24 24');
            iconSvg.setAttribute('fill', 'none');
            iconSvg.setAttribute('stroke', 'currentColor');
            iconSvg.setAttribute('stroke-width', '2');
            iconSvg.setAttribute('stroke-linecap', 'round');
            iconSvg.setAttribute('stroke-linejoin', 'round');
            
            const pathNode = document.createElementNS('http://www.w3.org/2000/svg', 'path');
            if (phaseIdx === 0) {
                // Beginner - feather
                pathNode.setAttribute('d', 'M20.24 12.24a6 6 0 0 0-8.49-8.49L5 10.5V19h8.5z');
            } else if (phaseIdx === 1) {
                // Intermediate - book-open
                pathNode.setAttribute('d', 'M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z');
            } else {
                // Advanced - award
                pathNode.setAttribute('d', 'M12 15l-2 5L12 9l2 11-2-5z M12 2a7 7 0 1 0 7 7 7 7 0 0 0-7-7z');
            }
            
            iconSvg.appendChild(pathNode);
            badge.appendChild(iconSvg);
            timelineItem.appendChild(badge);
            
            // Phase Header
            const header = document.createElement('h3');
            header.className = 'timeline-header';
            header.textContent = phase;
            timelineItem.appendChild(header);
            
            // Cards container for nodes in this phase
            const nodesContainer = document.createElement('div');
            nodesContainer.className = 'timeline-nodes';
            
            phaseItems.forEach(node => {
                const nodeCard = document.createElement('div');
                nodeCard.className = 'timeline-card';
                
                const cardTitle = document.createElement('h4');
                cardTitle.className = 'timeline-card-title';
                cardTitle.textContent = node.title;
                nodeCard.appendChild(cardTitle);
                
                const cardDesc = document.createElement('p');
                cardDesc.className = 'timeline-card-desc';
                cardDesc.textContent = node.desc;
                nodeCard.appendChild(cardDesc);
                
                nodesContainer.appendChild(nodeCard);
            });
            
            timelineItem.appendChild(nodesContainer);
            timelineContainer.appendChild(timelineItem);
        });
    }
}
