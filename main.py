from agents.content_agent import ContentAgent


def main():

    print("=" * 50)
    print("🤖 AI Content Agent")
    print("=" * 50)

    tool = input("Today's AI Tool: ")

    agent = ContentAgent()

    print("\n🔍 Researching...\n")

    research = agent.research(tool)

    print("✅ Research completed.")

    print("\n✍️ Writing LinkedIn post...\n")

    post = agent.generate_linkedin_post(research)

    print(post)

    print("\n🏷️ Generating hashtags...\n")

    hashtags = agent.generate_hashtags(research)

    print(hashtags)

    print("\n🎉 Done!")

    print("\nSaved files:")

    print("- research.md")
    print("- linkedin_post.md")
    print("- hashtags.txt")


if __name__ == "__main__":
    main()