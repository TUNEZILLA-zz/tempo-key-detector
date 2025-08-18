# AZ-900 Multiple Choice Flashcard App with Enhanced Features
# Improved version with better UI, more questions, and study features

import random
import time
import json
import os
from datetime import datetime
from typing import Dict, List, Tuple

class AZ900Quiz:
    def __init__(self):
        self.score_file = "quiz_scores.json"
        self.progress_file = "study_progress.json"
        self.questions = self.load_questions()
        self.scores = self.load_scores()
        self.progress = self.load_progress()
        
    def load_questions(self) -> Dict:
        """Load comprehensive AZ-900 questions organized by topic"""
        return {
            "Cloud Concepts": [
                {
                    "question": "What are the three main types of cloud computing?",
                    "choices": ["IaaS, PaaS, SaaS", "Public, Private, Hybrid", "Windows, Linux, Mac", "Compute, Storage, Network"],
                    "answer": 0,
                    "explanation": "IaaS (Infrastructure as a Service), PaaS (Platform as a Service), and SaaS (Software as a Service) are the three main cloud computing models."
                },
                {
                    "question": "Which cloud model provides the most control to the user?",
                    "choices": ["SaaS", "PaaS", "IaaS", "FaaS"],
                    "answer": 2,
                    "explanation": "IaaS provides the most control as users manage the operating system, applications, and data while the cloud provider manages the infrastructure."
                },
                {
                    "question": "What is a hybrid cloud?",
                    "choices": ["A cloud that uses multiple providers", "A combination of public and private cloud", "A cloud with both Windows and Linux", "A cloud that scales automatically"],
                    "answer": 1,
                    "explanation": "A hybrid cloud combines public and private cloud resources, allowing data and applications to be shared between them."
                },
                {
                    "question": "Which of the following is a benefit of cloud computing?",
                    "choices": ["Higher upfront costs", "Limited scalability", "Pay-as-you-go pricing", "Complex infrastructure management"],
                    "answer": 2,
                    "explanation": "Pay-as-you-go pricing is a key benefit, allowing organizations to pay only for the resources they use."
                }
            ],
            "Azure Core Services": [
                {
                    "question": "Which Azure service is best for hosting web applications?",
                    "choices": ["Azure Virtual Machines", "Azure App Service", "Azure Blob Storage", "Azure Functions"],
                    "answer": 1,
                    "explanation": "Azure App Service is a fully managed platform for building, deploying, and scaling web applications."
                },
                {
                    "question": "What is Azure Blob Storage used for?",
                    "choices": ["Relational database storage", "Storing large binary files", "Running virtual machines", "Managing user identities"],
                    "answer": 1,
                    "explanation": "Azure Blob Storage is designed for storing large amounts of unstructured data like images, videos, and documents."
                },
                {
                    "question": "Which service provides scalable cloud DNS hosting?",
                    "choices": ["Azure Traffic Manager", "Azure DNS", "Azure Front Door", "Azure Load Balancer"],
                    "answer": 1,
                    "explanation": "Azure DNS is a hosting service for DNS domains that provides fast DNS resolution and high availability."
                },
                {
                    "question": "What is Azure Virtual Machines used for?",
                    "choices": ["Storing data", "Running applications on virtualized hardware", "Managing databases", "Hosting static websites"],
                    "answer": 1,
                    "explanation": "Azure VMs allow you to run applications on virtualized hardware in the cloud."
                }
            ],
            "Security and Compliance": [
                {
                    "question": "Which Azure service provides secure storage for secrets and keys?",
                    "choices": ["Azure Monitor", "Azure Key Vault", "Azure Security Center", "Azure Policy"],
                    "answer": 1,
                    "explanation": "Azure Key Vault helps safeguard cryptographic keys and secrets used by cloud applications and services."
                },
                {
                    "question": "What is Azure Active Directory (Azure AD)?",
                    "choices": ["A database service", "A cloud-based identity and access management service", "A storage service", "A networking service"],
                    "answer": 1,
                    "explanation": "Azure AD is Microsoft's cloud-based identity and access management service."
                },
                {
                    "question": "What does MFA stand for in Azure security?",
                    "choices": ["Multi-Factor Authentication", "Multiple File Access", "Managed Firewall Access", "Microsoft File Authentication"],
                    "answer": 0,
                    "explanation": "Multi-Factor Authentication adds an extra layer of security by requiring additional verification beyond just a password."
                },
                {
                    "question": "What is Azure Security Center used for?",
                    "choices": ["Managing billing", "Writing applications", "Unified security management", "Tracking resource usage"],
                    "answer": 2,
                    "explanation": "Azure Security Center provides unified security management and advanced threat protection across hybrid cloud workloads."
                }
            ],
            "Pricing and Support": [
                {
                    "question": "What tool helps estimate costs for Azure services?",
                    "choices": ["Azure Monitor", "Azure Cost Management", "Azure Pricing Calculator", "Azure Advisor"],
                    "answer": 2,
                    "explanation": "The Azure Pricing Calculator helps estimate costs for Azure services before deployment."
                },
                {
                    "question": "What is an SLA in Azure?",
                    "choices": ["Software License Agreement", "Service Level Agreement", "System Link Agreement", "Service License Application"],
                    "answer": 1,
                    "explanation": "A Service Level Agreement (SLA) defines the level of service you can expect from Microsoft Azure."
                },
                {
                    "question": "Which Azure support plan offers 24/7 phone and email support?",
                    "choices": ["Basic", "Developer", "Standard", "Professional Direct"],
                    "answer": 3,
                    "explanation": "Professional Direct support plan offers 24/7 access to technical support engineers by phone and email."
                },
                {
                    "question": "What is Azure Cost Management used for?",
                    "choices": ["Running applications", "Monitoring and controlling Azure spending", "Managing virtual machines", "Storing data"],
                    "answer": 1,
                    "explanation": "Azure Cost Management helps monitor and control Azure spending and optimize resource use."
                }
            ],
            "Monitoring and Management": [
                {
                    "question": "Which tool aggregates logs and metrics for monitoring?",
                    "choices": ["Azure Security Center", "Azure Monitor", "Azure DevOps", "Azure Compliance Manager"],
                    "answer": 1,
                    "explanation": "Azure Monitor collects, analyzes, and acts on telemetry data from your Azure and on-premises environments."
                },
                {
                    "question": "What is Azure Resource Manager (ARM)?",
                    "choices": ["A database service", "A deployment and management service", "A security service", "A storage service"],
                    "answer": 1,
                    "explanation": "Azure Resource Manager is the deployment and management service for Azure that provides a management layer."
                },
                {
                    "question": "What is Azure Advisor?",
                    "choices": ["A chatbot assistant", "A personalized cloud consultant", "A billing tool", "A development platform"],
                    "answer": 1,
                    "explanation": "Azure Advisor is a personalized cloud consultant that helps you follow best practices to optimize your Azure deployments."
                },
                {
                    "question": "Which service helps create dashboards and visualizations?",
                    "choices": ["Azure Boards", "Azure DevOps", "Azure Log Analytics", "Azure Monitor"],
                    "answer": 3,
                    "explanation": "Azure Monitor includes features for creating dashboards and visualizations of your monitoring data."
                }
            ]
        }
    
    def load_scores(self) -> Dict:
        """Load quiz scores from file"""
        try:
            with open(self.score_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
    
    def load_progress(self) -> Dict:
        """Load study progress from file"""
        try:
            with open(self.progress_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {"topics": {}, "questions_answered": 0, "correct_answers": 0}
    
    def save_score(self, score: int, total: int, topic: str = "Mixed"):
        """Save quiz score with additional metadata"""
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.scores[date_str] = {
            "score": score,
            "total": total,
            "percentage": round((score / total) * 100, 1),
            "topic": topic
        }
        with open(self.score_file, 'w') as f:
            json.dump(self.scores, f, indent=2)
    
    def save_progress(self):
        """Save study progress"""
        with open(self.progress_file, 'w') as f:
            json.dump(self.progress, f, indent=2)
    
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_header(self, title: str):
        """Display a formatted header"""
        print("\n" + "="*60)
        print(f"🎯 {title}")
        print("="*60)
    
    def run_quiz(self, topic: str = None, num_questions: int = 10):
        """Run the quiz with specified topic and number of questions"""
        self.clear_screen()
        self.display_header("AZ-900 Quiz")
        
        # Select questions
        if topic and topic in self.questions:
            available_questions = self.questions[topic]
            quiz_questions = random.sample(available_questions, min(num_questions, len(available_questions)))
            topic_name = topic
        else:
            # Mix questions from all topics
            all_questions = []
            for topic_questions in self.questions.values():
                all_questions.extend(topic_questions)
            quiz_questions = random.sample(all_questions, min(num_questions, len(all_questions)))
            topic_name = "Mixed Topics"
        
        random.shuffle(quiz_questions)
        
        print(f"📚 Topic: {topic_name}")
        print(f"📝 Questions: {len(quiz_questions)}")
        print(f"⏱️  Time limit: 15 minutes")
        print("\n" + "-"*60)
        
        start_time = time.time()
        score = 0
        time_limit = 15 * 60  # 15 minutes
        
        for idx, question in enumerate(quiz_questions, 1):
            elapsed = time.time() - start_time
            if elapsed > time_limit:
                print("\n⏰ Time's up! Quiz ended early.")
                break
            
            remaining_time = time_limit - elapsed
            minutes = int(remaining_time // 60)
            seconds = int(remaining_time % 60)
            
            print(f"\n⏱️  Time remaining: {minutes:02d}:{seconds:02d}")
            print(f"📋 Question {idx}/{len(quiz_questions)}")
            print(f"🎯 Current Score: {score}/{idx-1}")
            print("\n" + "─"*50)
            
            print(f"\n❓ {question['question']}")
            for i, choice in enumerate(question['choices'], 1):
                print(f"   {i}. {choice}")
            
            # Get user answer
            while True:
                try:
                    user_input = input(f"\n💭 Your answer (1-{len(question['choices'])}): ").strip()
                    if user_input.lower() in ['q', 'quit', 'exit']:
                        print("\n👋 Quiz cancelled. Returning to main menu...")
                        return
                    
                    user_answer = int(user_input) - 1
                    if 0 <= user_answer < len(question['choices']):
                        break
                    else:
                        print(f"❌ Please enter a number between 1 and {len(question['choices'])}.")
                except ValueError:
                    print("❌ Please enter a valid number.")
            
            # Check answer
            if user_answer == question['answer']:
                print("✅ Correct!")
                score += 1
            else:
                correct_choice = question['choices'][question['answer']]
                print(f"❌ Incorrect. The correct answer is: {correct_choice}")
            
            # Show explanation
            print(f"💡 {question['explanation']}")
            
            # Update progress
            self.progress['questions_answered'] += 1
            if user_answer == question['answer']:
                self.progress['correct_answers'] += 1
            
            input("\n⏸️  Press Enter to continue...")
            self.clear_screen()
        
        # Quiz results
        percentage = round((score / len(quiz_questions)) * 100, 1)
        total_time = time.time() - start_time
        
        self.display_header("Quiz Results")
        print(f"📊 Final Score: {score}/{len(quiz_questions)} ({percentage}%)")
        print(f"⏱️  Time taken: {int(total_time // 60)}m {int(total_time % 60)}s")
        
        # Performance feedback
        if percentage >= 90:
            print("🌟 Excellent! You're well prepared for the AZ-900 exam!")
        elif percentage >= 80:
            print("👍 Good job! Keep studying to improve further.")
        elif percentage >= 70:
            print("📚 Not bad! Focus on the areas you missed.")
        else:
            print("📖 Keep studying! Review the topics you struggled with.")
        
        self.save_score(score, len(quiz_questions), topic_name)
        self.save_progress()
        
        input("\n⏸️  Press Enter to return to main menu...")
    
    def study_mode(self, topic: str = None):
        """Study mode with explanations and no scoring"""
        self.clear_screen()
        self.display_header("Study Mode")
        
        if topic and topic in self.questions:
            questions = self.questions[topic]
            topic_name = topic
        else:
            # Show topic selection
            print("📚 Available Topics:")
            for i, topic_name in enumerate(self.questions.keys(), 1):
                print(f"   {i}. {topic_name}")
            
            try:
                choice = int(input(f"\n💭 Select topic (1-{len(self.questions)}): ")) - 1
                topic_names = list(self.questions.keys())
                if 0 <= choice < len(topic_names):
                    topic = topic_names[choice]
                    questions = self.questions[topic]
                    topic_name = topic
                else:
                    print("❌ Invalid choice. Using mixed topics.")
                    questions = []
                    for topic_questions in self.questions.values():
                        questions.extend(topic_questions)
                    topic_name = "Mixed Topics"
            except ValueError:
                print("❌ Invalid input. Using mixed topics.")
                questions = []
                for topic_questions in self.questions.values():
                    questions.extend(topic_questions)
                topic_name = "Mixed Topics"
        
        random.shuffle(questions)
        
        print(f"📚 Topic: {topic_name}")
        print(f"📝 Questions: {len(questions)}")
        print("\n💡 In study mode, you'll see explanations for all answers.")
        print("⏸️  Press 'q' to quit at any time.")
        
        input("\n⏸️  Press Enter to start studying...")
        
        for idx, question in enumerate(questions, 1):
            self.clear_screen()
            print(f"\n📋 Question {idx}/{len(questions)}")
            print("─"*50)
            
            print(f"\n❓ {question['question']}")
            for i, choice in enumerate(question['choices'], 1):
                marker = "✅" if i-1 == question['answer'] else "  "
                print(f"   {marker} {i}. {choice}")
            
            print(f"\n💡 Explanation: {question['explanation']}")
            
            user_input = input("\n⏸️  Press Enter for next question (or 'q' to quit): ").strip()
            if user_input.lower() in ['q', 'quit', 'exit']:
                break
        
        print("\n👋 Study session ended. Returning to main menu...")
        input("⏸️  Press Enter to continue...")
    
    def view_scores(self):
        """Display quiz scores with statistics"""
        self.clear_screen()
        self.display_header("Quiz History")
        
        if not self.scores:
            print("📊 No quiz scores recorded yet.")
            input("\n⏸️  Press Enter to continue...")
            return
        
        # Calculate statistics
        total_quizzes = len(self.scores)
        all_percentages = [score_data['percentage'] for score_data in self.scores.values()]
        avg_percentage = round(sum(all_percentages) / len(all_percentages), 1)
        best_score = max(all_percentages)
        
        print(f"📈 Statistics:")
        print(f"   Total Quizzes: {total_quizzes}")
        print(f"   Average Score: {avg_percentage}%")
        print(f"   Best Score: {best_score}%")
        print(f"   Total Questions Answered: {self.progress['questions_answered']}")
        print(f"   Overall Accuracy: {round((self.progress['correct_answers'] / max(1, self.progress['questions_answered'])) * 100, 1)}%")
        
        print(f"\n📊 Recent Quiz Results:")
        print("─"*60)
        print(f"{'Date':<20} {'Score':<10} {'Topic':<20} {'Percentage':<10}")
        print("─"*60)
        
        # Show last 10 scores
        recent_scores = list(self.scores.items())[-10:]
        for date, score_data in recent_scores:
            date_short = date.split()[0]  # Just the date part
            print(f"{date_short:<20} {score_data['score']}/{score_data['total']:<8} {score_data['topic']:<20} {score_data['percentage']}%")
        
        input("\n⏸️  Press Enter to continue...")
    
    def show_progress(self):
        """Show detailed study progress"""
        self.clear_screen()
        self.display_header("Study Progress")
        
        total_answered = self.progress['questions_answered']
        total_correct = self.progress['correct_answers']
        overall_accuracy = round((total_correct / max(1, total_answered)) * 100, 1)
        
        print(f"📊 Overall Progress:")
        print(f"   Questions Answered: {total_answered}")
        print(f"   Correct Answers: {total_correct}")
        print(f"   Overall Accuracy: {overall_accuracy}%")
        
        if total_answered > 0:
            print(f"\n🎯 Performance Level:")
            if overall_accuracy >= 90:
                print("   🌟 Expert Level - Excellent preparation!")
            elif overall_accuracy >= 80:
                print("   👍 Advanced Level - Good understanding!")
            elif overall_accuracy >= 70:
                print("   📚 Intermediate Level - Keep studying!")
            else:
                print("   📖 Beginner Level - Focus on fundamentals!")
        
        input("\n⏸️  Press Enter to continue...")
    
    def main_menu(self):
        """Display main menu and handle user choices"""
        while True:
            self.clear_screen()
            self.display_header("AZ-900 Study Helper")
            
            print("📚 Main Menu:")
            print("   1. 🎯 Take Quiz (Mixed Topics)")
            print("   2. 📖 Study Mode")
            print("   3. 📊 View Quiz History")
            print("   4. 📈 Study Progress")
            print("   5. 🎯 Topic-Specific Quiz")
            print("   6. 🧹 Clear All Data")
            print("   7. 🚪 Exit")
            
            choice = input("\n💭 Choose an option (1-7): ").strip()
            
            if choice == '1':
                self.run_quiz()
            elif choice == '2':
                self.study_mode()
            elif choice == '3':
                self.view_scores()
            elif choice == '4':
                self.show_progress()
            elif choice == '5':
                self.topic_quiz_menu()
            elif choice == '6':
                self.clear_data()
            elif choice == '7':
                print("\n🎓 Good luck with your AZ-900 exam!")
                print("💪 You've got this!")
                break
            else:
                print("❌ Invalid option. Please try again.")
                input("⏸️  Press Enter to continue...")
    
    def topic_quiz_menu(self):
        """Menu for topic-specific quizzes"""
        self.clear_screen()
        self.display_header("Topic-Specific Quiz")
        
        print("📚 Available Topics:")
        for i, topic in enumerate(self.questions.keys(), 1):
            question_count = len(self.questions[topic])
            print(f"   {i}. {topic} ({question_count} questions)")
        
        try:
            choice = int(input(f"\n💭 Select topic (1-{len(self.questions)}): ")) - 1
            topic_names = list(self.questions.keys())
            if 0 <= choice < len(topic_names):
                topic = topic_names[choice]
                num_questions = len(self.questions[topic])
                self.run_quiz(topic, num_questions)
            else:
                print("❌ Invalid choice.")
                input("⏸️  Press Enter to continue...")
        except ValueError:
            print("❌ Invalid input.")
            input("⏸️  Press Enter to continue...")
    
    def clear_data(self):
        """Clear all saved data"""
        self.clear_screen()
        self.display_header("Clear All Data")
        
        print("⚠️  Warning: This will delete all quiz scores and progress!")
        confirm = input("Are you sure? Type 'YES' to confirm: ").strip()
        
        if confirm == 'YES':
            # Clear scores
            self.scores = {}
            if os.path.exists(self.score_file):
                os.remove(self.score_file)
            
            # Clear progress
            self.progress = {"topics": {}, "questions_answered": 0, "correct_answers": 0}
            if os.path.exists(self.progress_file):
                os.remove(self.progress_file)
            
            print("✅ All data cleared successfully!")
        else:
            print("❌ Operation cancelled.")
        
        input("⏸️  Press Enter to continue...")

def main():
    """Main function to run the AZ-900 quiz application"""
    quiz = AZ900Quiz()
    quiz.main_menu()

if __name__ == "__main__":
    main()
