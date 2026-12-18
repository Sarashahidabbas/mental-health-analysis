# Why Mental Health Tools Need Local Slang: Lessons from a Sheng Dialogue Dataset

Most open mental health datasets are written in formal English or standard medical language. When researchers build chatbots, sentiment trackers, or text analysis tools, they usually train them on Western therapy transcripts or English social media posts. 

That approach misses how people actually talk when they are stressed or hurt. In Nairobi, young adults rarely describe their feelings using textbook clinical words. They use Sheng, an everyday urban mix of Swahili, English, and local slang.

## The background behind local mental health data

Global mental health research has a data gap. Over 80% of people living with mental health conditions live in low- and middle-income countries, yet almost all public language datasets come from North America and Europe. In Kenya, mental health resources are scarce, and professional therapy remains out of reach for many people due to cost and a shortage of specialists.

Because formal care is hard to access, young people often turn to peers, social media, or digital chat tools first. When they do, they code-switch. A single sentence might mix English words like "stress" or "depressed" with Swahili grammar and Nairobi slang like "maze," "sina doo" (I have no money), or "mimi ni mzigo" (I am a burden).

To study how this works in practice, researchers at Strathmore University published the Sheng Mental Health Dataset on Zenodo in January 2025. The file contains multi-turn conversations between users sharing personal struggles and a supportive assistant replying in the same everyday dialect.

## Why studying this data is necessary

Standard language models often fail when they encounter code-switched slang. An English-only tool might miss idioms of severe distress, misread humor or understatement, or respond with stiff, translated phrasing that feels cold to the user. Studying local datasets solves three practical problems:

* **Catching real warning signs.** People hide pain behind local expressions. Recognizing phrases like "sitaki kuishi tena" (I do not want to live anymore) or "kujiharm" (self-harm) ensures automated tools and researchers do not overlook crisis signals.
* **Understanding local barriers to care.** Text from a specific community reveals why people avoid help. In these transcripts, users rarely reject care out of ignorance. They avoid it because they cannot afford gym memberships or private clinics, or because relatives dismiss abuse as a "family issue."
* **Connecting people to real help.** Generic advice to "call a hotline" fails if the tool lists numbers from another country. Good local support points people to services that actually operate in their city.

## What 198 unique conversations show

The raw dataset file contains repeated blocks of conversations, so deduplicating the entries is the first step before counting themes. Once duplicates are removed, 198 unique dialogue pairs remain.

More than half of those conversations (116 pairs, or 58.6%) focus on everyday pressure rather than named psychiatric conditions. Users talk about exhausting jobs, unpaid bills ("bills lazima zilipwe"), poor sleep, and the stress of watching peers succeed while feeling stuck ("kila mtu anaonekana ameomoka, mimi bado").

The remaining conversations fall into six deeper areas:
* Depression and hopelessness: 23 pairs (11.6%)
* Self-harm and suicidal thoughts: 17 pairs (8.6%)
* Anger and emotional control: 16 pairs (8.1%)
* Domestic and family violence: 15 pairs (7.6%)
* Grief and bereavement: 7 pairs (3.5%)
* Trauma and PTSD: 4 pairs (2.0%)

## How peer language builds trust

Across the transcripts, users explain why they keep their struggles secret. Many fear that friends or parents will call them weak or accuse them of overreacting. Others doubt that therapy works at all ("rafiki yangu aliniambia therapy ni useless").

The assistant in this dataset meets that hesitation with plain, peer-level warmth instead of medical terms. In 66.2% of replies, it opens with familiar Sheng condolences like "Pole sana" or "Iza sana mtu wangu," normalizes the feeling, and suggests free, simple habits such as writing feelings down on a phone, taking a short walk, or breaking daily tasks into small steps.

When a user mentions suicidal thoughts, self-harm, domestic violence, or trauma, the assistant shifts from general encouragement to concrete local referrals. It directs users to specific Kenyan organizations, including Befrienders Kenya, Kenya Red Cross, Chiromo Mental Health, Amani Counseling Centre, Nairobi Women's Hospital GBVRC, Usikimye Kenya, and the 1195 GBV hotline.

## Moving forward with local datasets

Building useful mental health tools requires more than large English models. It requires clean, open datasets that reflect how real communities speak, worry, and ask for support. Cleaning and analyzing corpora like the Strathmore University dataset gives developers and public health researchers a clear starting point for building tools that actually fit the people using them.
