crypto_db = {
    "Bitcoin": {
        "price_trend": "rising",
        "market_cap": "high",
        "energy_use": "high",
        "sustainability_score": 3
    },
    "Ethereum": {
        "price_trend": "stable",
        "market_cap": "high",
        "energy_use": "medium",
        "sustainability_score": 6
    },
    "Cardano": {
        "price_trend": "rising",
        "market_cap": "medium",
        "energy_use": "low",
        "sustainability_score": 8
    },
    "Solana": {
        "price_trend": "volatile",
        "market_cap": "medium",
        "energy_use": "low",
        "sustainability_score": 7
    },
    "Algorand": {
        "price_trend": "stable",
        "market_cap": "low",
        "energy_use": "low",
        "sustainability_score": 9
    }
}

def crypto_buddy():
    print("Hey there! I'm CryptoBuddy 🌱💻")
    print("Let's find you cryptocurrencies that are profitable AND sustainable!")
    print("You can ask me about:\n- Trending coins\n- Sustainable options\n- Best long-term investments")
    print("Type 'exit' anytime to quit\n")
    
    while True:
        user_input = input("You: ").lower()
        
        if "exit" in user_input:
            print("CryptoBuddy: Remember - crypto is risky! Always do your own research. Goodbye! 👋")
            break
            
        # Disclaimer reminder
        if "invest" in user_input or "buy" in user_input:
            print("CryptoBuddy: Heads up! I'm not a financial advisor. Crypto investments carry risk. 🔔")
        
        # 1. Sustainability-focused queries
        if "sustainable" in user_input or "green" in user_input or "eco" in user_input:
            sustainable_coins = [coin for coin in crypto_db if crypto_db[coin]["sustainability_score"] >= 7]
            if sustainable_coins:
                recommendations = sorted(sustainable_coins, 
                                         key=lambda x: crypto_db[x]["sustainability_score"], 
                                         reverse=True)
                print(f"CryptoBuddy: Top sustainable coins: {', '.join(recommendations)} 🌱")
                best = recommendations[0]
                print(f"Consider {best} (Sustainability: {crypto_db[best]['sustainability_score']}/10)!")
            else:
                print("CryptoBuddy: No high-sustainability coins found. Try Algorand or Cardano! 💡")
        
        # 2. Profitability-focused queries
        elif "profit" in user_input or "trend" in user_input or "grow" in user_input:
            rising_coins = [coin for coin in crypto_db if crypto_db[coin]["price_trend"] == "rising"]
            if rising_coins:
                # Prioritize high market cap coins
                recommendations = sorted(rising_coins, 
                                         key=lambda x: (crypto_db[x]["market_cap"] == "high", 
                                                        crypto_db[x]["sustainability_score"]), 
                                         reverse=True)
                print(f"CryptoBuddy: Currently trending: {', '.join(recommendations)} 📈")
                print(f"Top pick: {recommendations[0]} (Sustainable score: {crypto_db[recommendations[0]]['sustainability_score']}/10)")
            else:
                print("CryptoBuddy: Market's quiet now. Consider stable coins like Ethereum for safety! ⚖️")
        
        # 3. Balanced recommendations
        elif "long-term" in user_input or "balance" in user_input or "advice" in user_input:
            # Filter coins with good sustainability AND positive trend
            ideal_coins = [
                coin for coin in crypto_db 
                if crypto_db[coin]["sustainability_score"] >= 6 
                and crypto_db[coin]["price_trend"] in ["rising", "stable"]
            ]
            
            if ideal_coins:
                # Score = 70% sustainability + 30% market position
                recommendations = sorted(ideal_coins,
                                         key=lambda x: (0.7 * crypto_db[x]["sustainability_score"] + 
                                                        (10 if crypto_db[x]["market_cap"] == "high" else 5)),
                                         reverse=True)
                best = recommendations[0]
                details = crypto_db[best]
                print(f"CryptoBuddy: For long-term growth: {best} 🚀")
                print(f"• Trend: {details['price_trend'].capitalize()}")
                print(f"• Sustainability: {details['sustainability_score']}/10 🌿")
                print(f"• Market Position: {details['market_cap'].capitalize()}")
            else:
                print("CryptoBuddy: Cardano is usually a solid balanced option! 💎")
        
        # 4. Specific coin queries
        elif any(coin.lower() in user_input for coin in crypto_db.keys()):
            for coin in crypto_db:
                if coin.lower() in user_input:
                    details = crypto_db[coin]
                    print(f"CryptoBuddy: {coin} Report 📊")
                    print(f"Price Trend: {details['price_trend'].capitalize()}")
                    print(f"Sustainability: {details['sustainability_score']}/10 ({details['energy_use']} energy)")
                    print(f"Risk: {'Lower' if details['market_cap'] == 'high' else 'Medium'} (Market Cap: {details['market_cap']})")
                    # Add simple recommendation logic
                    if details["sustainability_score"] >= 7 and details["price_trend"] == "rising":
                        print(f"Verdict: Strong candidate! 👍")
                    elif details["sustainability_score"] < 4:
                        print(f"Verdict: Eco-unfriendly ⚠️")
                    break
        
        # 5. Fallback response
        else:
            print("CryptoBuddy: Try asking about:\n- 'Sustainable coins'\n- 'Trending cryptos'\n- 'Long-term investments'\n- Specific coins like Bitcoin")

# Start the chatbot
if __name__ == "__main__":
    crypto_buddy()