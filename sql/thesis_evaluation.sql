/*
  毕业论文智能评级系统
  数据库：thesis_evaluation
  版本：MySQL 8.0
  适配：Flask后端 + Vue3前端
  毕业设计专用
*/

CREATE DATABASE IF NOT EXISTS thesis_evaluation
DEFAULT CHARACTER SET utf8mb4
DEFAULT COLLATE utf8mb4_unicode_ci;

USE thesis_evaluation;

/* ===================================== */
/* 1. 用户表（3类角色：管理员/教师/学生）  */
/* ===================================== */
DROP TABLE IF EXISTS `user`;
CREATE TABLE `user` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT '用户ID',
  `username` VARCHAR(50) NOT NULL UNIQUE COMMENT '账号',
  `password` VARCHAR(255) NOT NULL COMMENT '密码',
  `real_name` VARCHAR(50) DEFAULT '' COMMENT '真实姓名',
  `role` VARCHAR(20) NOT NULL COMMENT '角色：admin/teacher/student',
  `college` VARCHAR(100) DEFAULT '' COMMENT '学院',
  `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  INDEX idx_role (`role`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

/* 初始化默认账号 */
INSERT INTO `user` (username, password, real_name, role) VALUES
('admin', '123456', '教务处管理员', 'admin'),
('teacher1', '123456', '张老师', 'teacher'),
('student1', '123456', '小明', 'student');

/* ===================================== */
/* 2. 论文表（PDF上传 + 解析状态）        */
/* ===================================== */
DROP TABLE IF EXISTS `thesis`;
CREATE TABLE `thesis` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT '论文ID',
  `student_id` INT NOT NULL COMMENT '上传学生ID',
  `title` VARCHAR(255) NOT NULL COMMENT '论文标题',
  `file_path` VARCHAR(512) NOT NULL COMMENT 'PDF存储路径',
  `struct_json_path` VARCHAR(512) DEFAULT '' COMMENT '结构化JSON路径',
  `status` VARCHAR(30) DEFAULT 'pending' COMMENT '状态：pending/parsed/evaluated',
  `upload_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '上传时间',
  FOREIGN KEY (`student_id`) REFERENCES `user`(`id`),
  INDEX idx_student (`student_id`),
  INDEX idx_status (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='论文信息表';

/* ===================================== */
/* 3. 多模态解析结果表（文本/表格/公式）  */
/* ===================================== */
DROP TABLE IF EXISTS `thesis_parse_result`;
CREATE TABLE `thesis_parse_result` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT '解析ID',
  `thesis_id` INT NOT NULL COMMENT '论文ID',
  `chapters` JSON DEFAULT NULL COMMENT '论文章节拆分',
  `tables` JSON DEFAULT NULL COMMENT '提取表格',
  `formulas` JSON DEFAULT NULL COMMENT '提取公式',
  `codes` JSON DEFAULT NULL COMMENT '提取代码',
  `full_text` LONGTEXT DEFAULT NULL COMMENT '全文文本',
  `parse_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '解析时间',
  FOREIGN KEY (`thesis_id`) REFERENCES `thesis`(`id`),
  INDEX idx_thesis (`thesis_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='论文多模态解析结果表';

/* ===================================== */
/* 4. 多模型智能评分表（DeepSeek + Qwen） */
/* ===================================== */
DROP TABLE IF EXISTS `model_evaluation`;
CREATE TABLE `model_evaluation` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT '评分ID',
  `thesis_id` INT NOT NULL COMMENT '论文ID',
  `model_name` VARCHAR(50) NOT NULL COMMENT '模型名称：DeepSeek / Qwen',
  `tech_score` FLOAT DEFAULT 0 COMMENT '技术实现',
  `academic_score` FLOAT DEFAULT 0 COMMENT '学术规范',
  `innovation_score` FLOAT DEFAULT 0 COMMENT '创新价值',
  `structure_score` FLOAT DEFAULT 0 COMMENT '结构完整性',
  `evaluate_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '评分时间',
  FOREIGN KEY (`thesis_id`) REFERENCES `thesis`(`id`),
  INDEX idx_model (`model_name`),
  INDEX idx_thesis_model (`thesis_id`, `model_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='多LLM模型评分表';

/* ===================================== */
/* 5. 最终评级结果表（融合评分 + NDCG）   */
/* ===================================== */
DROP TABLE IF EXISTS `evaluation_result`;
CREATE TABLE `evaluation_result` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT '结果ID',
  `thesis_id` INT NOT NULL COMMENT '论文ID',
  `tech_score` FLOAT DEFAULT 0 COMMENT '技术实现',
  `academic_score` FLOAT DEFAULT 0 COMMENT '学术规范',
  `innovation_score` FLOAT DEFAULT 0 COMMENT '创新价值',
  `structure_score` FLOAT DEFAULT 0 COMMENT '结构完整性',
  `final_score` FLOAT DEFAULT 0 COMMENT '最终总分',
  `ndcg` FLOAT DEFAULT 0 COMMENT 'NDCG指标',
  `problem_details` JSON DEFAULT NULL COMMENT '问题明细（章节+类型+依据）',
  `suggestions` TEXT DEFAULT NULL COMMENT '整改建议',
  `evaluate_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '评级时间',
  FOREIGN KEY (`thesis_id`) REFERENCES `thesis`(`id`),
  INDEX idx_thesis_eval (`thesis_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='论文最终评级结果表';

/* ===================================== */
/* 6. 系统配置表（权重、参数、阈值）     */
/* ===================================== */
DROP TABLE IF EXISTS `system_config`;
CREATE TABLE `system_config` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT '配置ID',
  `param_key` VARCHAR(100) NOT NULL UNIQUE COMMENT '参数键',
  `param_value` JSON NOT NULL COMMENT '参数值',
  `description` VARCHAR(255) DEFAULT '' COMMENT '说明',
  `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='系统参数配置表';

/* 初始化系统参数 */
INSERT INTO `system_config` (param_key, param_value, description) VALUES
('llm_weights', '{"DeepSeek": 0.5, "Qwen": 0.5}', '多模型评分融合权重'),
('evaluation_dimensions', '["技术实现","学术规范","创新价值","结构完整性"]', '评级维度'),
('ndcg_threshold', '0.85', 'NDCG合格阈值'),
('score_pass_line', '80', '评分合格线');

/* ===================================== */
/* 7. 报告导出记录表（可选）              */
/* ===================================== */
DROP TABLE IF EXISTS `report_export`;
CREATE TABLE `report_export` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT '记录ID',
  `thesis_id` INT NOT NULL COMMENT '论文ID',
  `report_type` VARCHAR(20) DEFAULT 'excel' COMMENT 'excel/pdf',
  `file_path` VARCHAR(512) NOT NULL COMMENT '报告路径',
  `export_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '导出时间',
  FOREIGN KEY (`thesis_id`) REFERENCES `thesis`(`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='评级报告导出记录表';

/* 完成 */
SELECT '数据库初始化完成，包含：用户、论文、解析、多模型评分、评级结果、系统配置' AS msg;