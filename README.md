<div align="center">
  <h1>Sheng Mental Health Support: Qualitative Analysis of Code-Switched Help-Seeking</h1>
  <p>Thematic and linguistic breakdown of the Strathmore University Sheng Mental Health Dataset (2025).</p>
</div>

<hr>

<h2>Overview</h2>
<p>
  Most open mental health datasets use formal English or standard clinical language. Young adults in Nairobi often describe emotional distress in Sheng, a code-switched mix of Swahili, English, and local slang. This repository cleans and categorizes 198 unique conversational pairs from the <a href="https://zenodo.org">Strathmore University Sheng Mental Health Dataset</a> to examine how users frame psychological distress and how the assistant responds.
</p>

<h2>Key findings from the transcripts</h2>
<ul>
  <li><strong>Everyday pressures dominate the corpus.</strong> Out of 198 unique user prompts, 116 (58.6%) center on work burnout, unpaid bills, sleep disruption, peer comparison, and general anxiety.</li>
  <li><strong>Stigma blocks formal care.</strong> Users repeatedly hesitate to talk to family or friends because they expect to be called weak or told they are overreacting. Cost and skepticism toward therapy also appear as barriers.</li>
  <li><strong>The assistant relies on peer framing before clinical referral.</strong> In 66.2% of replies, the assistant normalizes the user's feelings in casual Sheng ("Pole sana", "Iza sana mtu wangu") and encourages talking to a trusted friend or taking small daily steps.</li>
  <li><strong>High-risk prompts trigger local Kenyan referrals.</strong> For suicidal thoughts, self-harm, grief, trauma, and domestic violence, the assistant directs users to specific Kenyan organizations, including Befrienders Kenya, Kenya Red Cross, Chiromo Mental Health, Amani Counseling Centre, Nairobi Women's Hospital GBVRC, Usikimye Kenya, and the 1195 GBV hotline.</li>
</ul>

<h2>Repository structure</h2>

<pre>
├── scripts/
│   └── clean_dataset.py                  # Deduplication and keyword tagging script
├── blog_post.md                          # Long-form qualitative overview
├── requirements.txt                      # Python dependencies
├── training_data.jsonl                   # Original Zenodo dataset
├── LICENSE
└── README.md
</pre>


<table>
  <thead>
    <tr>
      <th>Theme</th>
      <th>Count</th>
      <th>Share</th>
      <th>Example user phrasing</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Stress, anxiety &amp; life pressure</td>
      <td>116</td>
      <td>58.6%</td>
      <td>"Naishi na stress ya job kila siku." / "bills lazima zilipwe."</td>
    </tr>
    <tr>
      <td>Depression &amp; hopelessness</td>
      <td>23</td>
      <td>11.6%</td>
      <td>"Nafeel tu kama mimi ni mzigo kwa kila mtu."</td>
    </tr>
    <tr>
      <td>Self-harm &amp; suicidal ideation</td>
      <td>17</td>
      <td>8.6%</td>
      <td>"Ni normal kuwa na suicidal thoughts?" / "kujiharm"</td>
    </tr>
    <tr>
      <td>Anger &amp; emotional control</td>
      <td>16</td>
      <td>8.1%</td>
      <td>"Nikikasirika huwa napiga vitu ama watu."</td>
    </tr>
    <tr>
      <td>Domestic &amp; family violence</td>
      <td>15</td>
      <td>7.6%</td>
      <td>"Kuna violence mob kwa nyumba, na sijui nitaishi aje."</td>
    </tr>
    <tr>
      <td>Grief &amp; bereavement</td>
      <td>7</td>
      <td>3.5%</td>
      <td>"Nimepoteza mtu important sana kwangu, na siwezi ata kucope nayo."</td>
    </tr>
    <tr>
      <td>Trauma &amp; PTSD</td>
      <td>4</td>
      <td>2.0%</td>
      <td>"Kuna vitu nilipitia kitambo ata siwezi explain. Zinani haunt kila siku."</td>
    </tr>
  </tbody>
</table>

<h2>Assistant support strategies</h2>

<pre>
Peer validation &amp; social connection    | ██████████████████████████  131 (66.2%)
General therapy or counselor referral  | ████████                     38 (19.2%)
Self-care &amp; daily coping habits        | ███                          15 (7.6%)
Local Kenyan crisis &amp; hotline referral | ███                          14 (7.1%)
</pre>

<details>
  <summary><strong>Data cleaning note (deduplication)</strong></summary>
  <p>
    The raw <code>training_data.jsonl</code> file contains repeated blocks of conversations. Run <code>scripts/clean_dataset.py</code> before reproducing these counts so duplicate turns do not skew theme frequencies.
  </p>
</details>

<h2>Repository structure</h2>

<pre>
├── data/
│   ├── training_data.jsonl               # Original Zenodo file
│   └── cleaned_sheng_mental_health.csv   # 198 deduplicated pairs with theme labels
├── scripts/
│   └── clean_dataset.py                  # Deduplication and keyword tagging script
├── requirements.txt
└── README.md
</pre>

<h2>Dataset citation &amp; licensing</h2>
<p>
  <strong>Dataset:</strong> Strathmore University. (2025). <em>Sheng Mental Health Dataset</em> [Dataset]. Zenodo. <a href="https://zenodo.org">https://zenodo.org</a><br>
  <strong>Code:</strong> All preprocessing scripts and analysis summaries in this repository are licensed under the MIT License.
</p>
