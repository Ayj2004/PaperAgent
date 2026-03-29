graduation-thesis-evaluation/
├── backend/                # 后端Flask服务
│   ├── app/                # 核心业务模块
│   │   ├── __init__.py     # Flask应用初始化
│   │   ├── config.py       # 配置文件（数据库、模型参数）
│   │   ├── models/         # 数据库模型
│   │   ├── routes/         # 接口路由
│   │   ├── services/       # 核心业务服务
│   │   │   ├── ocr_service.py      # 多模态解析服务
│   │   │   ├── agent_service.py    # 多智能体评级服务
│   │   │   ├── fusion_service.py   # 评分融合服务
│   │   │   ├── visualize_service.py # 可视化服务
│   │   │   └── suggestion_service.py # 整改建议服务
│   │   └── utils/          # 工具类（OCR、LLM调用、数据处理）
│   ├── requirements.txt    # 后端依赖
│   └── run.py              # 启动文件
├── frontend/               # 前端Vue3项目
│   ├── public/             # 静态资源
│   ├── src/
│   │   ├── api/            # 接口封装
│   │   ├── components/     # 通用组件
│   │   ├── views/          # 页面视图
│   │   ├── router/         # 路由
│   │   ├── store/          # 状态管理
│   │   ├── utils/          # 前端工具
│   │   ├── main.js         # 入口文件
│   │   └── App.vue         # 根组件
│   ├── package.json        # 前端依赖
│   └── vite.config.js      # 构建配置
└── sql/                    # 数据库脚本
    └── init_database.sql   # 初始化表结构