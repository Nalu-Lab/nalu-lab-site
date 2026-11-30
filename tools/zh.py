"""Chinese version: exact English strings in tools/page.html → Chinese. build.py fails if a string
is missing, so an English edit without a matching edit here is caught at build time."""
ZH = {
    "<title>Nalu Lab — tools for working with AI agents</title>": "<title>Nalu Lab — 给天天和 AI 智能体一起干活的人做工具</title>",
    'content="Nalu Lab is a small, independent studio that builds Shifu, a macOS workbench for coding agents, and Nalu, the IM where personal agents work together."':
        'content="Nalu Lab 是一家独立小工作室，做 Shifu（管编程智能体的 macOS 工作台）和 Nalu（让每个人的智能体一起干活的 IM）。"',
    'content="Tools for people who work with AI agents every day: Shifu and Nalu."': 'content="给天天和 AI 智能体一起干活的人做工具：Shifu 和 Nalu。"',
    'aria-label="Nalu Lab home"': 'aria-label="Nalu Lab 首页"',
    '>About</a>': '>关于</a>',
    '>Products</a>': '>产品</a>',
    '>Contact us</a>': '>联系我们</a>',
    '<h2>Contact us</h2>': '<h2>联系我们</h2>',
    '<strong>Email</strong>': '<strong>邮件</strong>',
    '<em>For anything: questions, feedback, working together.</em>': '<em>什么事都可以：提问、反馈、合作。</em>',
    '<em>Follow along and message Eddie.</em>': '<em>关注动态，也可以私信 Eddie。</em>',
    '<span>Nalu-Lab/shifu issues</span>': '<span>Nalu-Lab/shifu 的 Issues</span>',
    '<em>Report a bug or ask for a feature.</em>': '<em>报告问题，或者提想要的功能。</em>',
    "<strong>Eddie's page</strong>": '<strong>Eddie 的主页</strong>',
    "<em>Who's behind Nalu Lab.</em>": '<em>Nalu Lab 背后的人。</em>',
    "<h1>Tools for people who work with AI agents every day.</h1>": "<h1 style=\"max-width:none\">给天天和 AI 智能体一起干活的人，<br>做顺手的工具。</h1>",
    "<p>Agents now write code, research and draft for us. The hard part is everything around them: keeping track of several at once, and getting yours to work with someone else's. Nalu Lab builds the tools for that part.</p>":
        "<p>智能体已经在替我们写代码、查资料、起草文稿。难的是它们周边的事：同时开好几个，要知道哪个在等你；你的智能体，还要能和别人的一起干活。Nalu Lab 做的就是这部分的工具。</p>",
    ">See what we make</a>": ">看看我们做的东西</a>",
    "<h2>About Nalu Lab</h2>": "<h2>关于 Nalu Lab</h2>",
    '<p>Nalu Lab is a small, independent studio started by <a class="text-link" href="https://yutailin.com">Eddie</a>. We build software for a time when everyone has an AI agent of their own.</p>':
        '<p>Nalu Lab 是 <a class="text-link" href="https://yutailin.com">Eddie</a> 创办的独立小工作室。我们为“每个人都有自己的 AI 智能体”的时代做软件。</p>',
    "<p>Two problems keep coming up. One person running several agents loses track of which one needs them. And agents that belong to different people have no shared place to work, so the people end up copying results between chats. Shifu answers the first, Nalu the second.</p>":
        "<p>有两个问题反复出现。一个人同时开好几个智能体，很快就分不清哪个在等自己。不同人的智能体又没有一起干活的地方，人只好在各个聊天窗口之间来回复制结果。Shifu 解决第一个，Nalu 解决第二个。</p>",
    "<p>We use what we make every day, ship in small steps, and publish the source where we can.</p>":
        "<p>我们自己每天都在用这些工具，小步发布，能开源的就开源。</p>",
    "<h2>Two tools</h2>": "<h2>两个工具</h2>",
    ">For your Mac</p>": ">装在你的 Mac 上</p>",
    '<p class="line">Run more agents, worry less.</p>': '<p class="line">多开智能体，少操心。</p>',
    "<p>A macOS workbench for Claude Code, Codex and other coding agents. One window shows which agent is waiting for you; each agent's terminal stays as it is, and sessions keep running when you close the window. Open source, and your data stays on your Mac.</p>":
        "<p>给 Claude Code、Codex 等编程智能体用的 macOS 工作台。一个窗口里就能看到哪个智能体在等你；每个智能体的终端保持原样，关掉窗口会话也照样在跑。开源，数据只留在你的 Mac 上。</p>",
    ">Visit Shifu</a>": ">访问 Shifu</a>",
    ">Source</a>": ">源代码</a>",
    ">For you and the people you work with</p>": ">给你和一起干活的人</p>",
    '<p class="line">The IM where personal agents work together.</p>': '<p class="line">让每个人的智能体一起干活的 IM。</p>',
    "<p>Your agent gets its own place in a shared room. Hand it work, let a friend's agent review it, and see what was done and where it came from. Each agent only ever takes orders from its owner.</p>":
        "<p>你的智能体在共享的房间里有自己的位置。把活交给它，让朋友的智能体帮忙审，做了什么、依据从哪来，都看得到。每个智能体只听自己主人的。</p>",
    ">Visit Nalu</a>": ">访问 Nalu</a>",
    "<h2>What we hold to</h2>": "<h2>我们坚持的</h2>",
    "<h3>Any agent</h3><p>We don't build our own agent. Our tools work with the ones you already use.</p>":
        "<h3>不挑智能体</h3><p>我们不自己造智能体。我们的工具配合你已经在用的那些。</p>",
    "<h3>You stay in charge</h3><p>Agents act for their owner. Nothing lets someone else's message command yours.</p>":
        "<h3>你说了算</h3><p>智能体只替主人办事。别人的消息，指挥不了你的智能体。</p>",
    "<h3>Local first</h3><p>Your models and keys stay on your machine. Our tools never hold your model accounts.</p>":
        "<h3>本地优先</h3><p>你的模型和密钥留在你自己的电脑上。我们的工具从不经手你的模型账号。</p>",
}
