/*
 Navicat Premium Data Transfer

 Source Server         : IT
 Source Server Type    : MySQL
 Source Server Version : 80040 (8.0.40)
 Source Host           : localhost:3306
 Source Schema         : art_show

 Target Server Type    : MySQL
 Target Server Version : 80040 (8.0.40)
 File Encoding         : 65001

 Date: 10/11/2025 19:34:57
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for achievement_categories
-- ----------------------------
DROP TABLE IF EXISTS `achievement_categories`;
CREATE TABLE `achievement_categories`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '优秀成果类别配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of achievement_categories
-- ----------------------------

-- ----------------------------
-- Table structure for artwork_types
-- ----------------------------
DROP TABLE IF EXISTS `artwork_types`;
CREATE TABLE `artwork_types`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '绘画作品形式配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of artwork_types
-- ----------------------------
INSERT INTO `artwork_types` VALUES (1, 'oil painting', '油画', 1);
INSERT INTO `artwork_types` VALUES (2, 'traditional painting', '国画', 1);

-- ----------------------------
-- Table structure for auth_group
-- ----------------------------
DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE `auth_group`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `name`(`name` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 5 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '用户组（管理员组，用户组，审核组，日志组）' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of auth_group
-- ----------------------------
INSERT INTO `auth_group` VALUES (2, '审核员组');
INSERT INTO `auth_group` VALUES (4, '日志员组');
INSERT INTO `auth_group` VALUES (1, '用户组');
INSERT INTO `auth_group` VALUES (3, '管理员组');

-- ----------------------------
-- Table structure for auth_group_permissions
-- ----------------------------
DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE `auth_group_permissions`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL COMMENT '关联auth_group.id',
  `permission_id` int NOT NULL COMMENT '关联auth_permission.id',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_group_permissions_group_id_permission_id_0cd325b0_uniq`(`group_id` ASC, `permission_id` ASC) USING BTREE,
  INDEX `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm`(`permission_id` ASC) USING BTREE,
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 22 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '哪个组有哪些权限\r\n' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of auth_group_permissions
-- ----------------------------
INSERT INTO `auth_group_permissions` VALUES (14, 1, 189);
INSERT INTO `auth_group_permissions` VALUES (15, 2, 189);
INSERT INTO `auth_group_permissions` VALUES (1, 2, 193);
INSERT INTO `auth_group_permissions` VALUES (16, 3, 189);
INSERT INTO `auth_group_permissions` VALUES (18, 3, 190);
INSERT INTO `auth_group_permissions` VALUES (2, 3, 193);
INSERT INTO `auth_group_permissions` VALUES (3, 3, 194);
INSERT INTO `auth_group_permissions` VALUES (4, 3, 195);
INSERT INTO `auth_group_permissions` VALUES (6, 3, 196);
INSERT INTO `auth_group_permissions` VALUES (17, 4, 189);
INSERT INTO `auth_group_permissions` VALUES (19, 4, 191);
INSERT INTO `auth_group_permissions` VALUES (13, 4, 192);
INSERT INTO `auth_group_permissions` VALUES (5, 4, 196);
INSERT INTO `auth_group_permissions` VALUES (20, 4, 198);
INSERT INTO `auth_group_permissions` VALUES (21, 4, 199);

-- ----------------------------
-- Table structure for auth_permission
-- ----------------------------
DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE `auth_permission`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '权限描述',
  `content_type_id` int NOT NULL COMMENT '关联的模型',
  `codename` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '权限代码',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_permission_content_type_id_codename_01ab375a_uniq`(`content_type_id` ASC, `codename` ASC) USING BTREE,
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 264 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '所有权限\r\n' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of auth_permission
-- ----------------------------
INSERT INTO `auth_permission` VALUES (1, 'Can add log entry', 1, 'add_logentry');
INSERT INTO `auth_permission` VALUES (2, 'Can change log entry', 1, 'change_logentry');
INSERT INTO `auth_permission` VALUES (3, 'Can delete log entry', 1, 'delete_logentry');
INSERT INTO `auth_permission` VALUES (4, 'Can view log entry', 1, 'view_logentry');
INSERT INTO `auth_permission` VALUES (5, 'Can add permission', 2, 'add_permission');
INSERT INTO `auth_permission` VALUES (6, 'Can change permission', 2, 'change_permission');
INSERT INTO `auth_permission` VALUES (7, 'Can delete permission', 2, 'delete_permission');
INSERT INTO `auth_permission` VALUES (8, 'Can view permission', 2, 'view_permission');
INSERT INTO `auth_permission` VALUES (9, 'Can add group', 3, 'add_group');
INSERT INTO `auth_permission` VALUES (10, 'Can change group', 3, 'change_group');
INSERT INTO `auth_permission` VALUES (11, 'Can delete group', 3, 'delete_group');
INSERT INTO `auth_permission` VALUES (12, 'Can view group', 3, 'view_group');
INSERT INTO `auth_permission` VALUES (13, 'Can add content type', 4, 'add_contenttype');
INSERT INTO `auth_permission` VALUES (14, 'Can change content type', 4, 'change_contenttype');
INSERT INTO `auth_permission` VALUES (15, 'Can delete content type', 4, 'delete_contenttype');
INSERT INTO `auth_permission` VALUES (16, 'Can view content type', 4, 'view_contenttype');
INSERT INTO `auth_permission` VALUES (17, 'Can add user', 5, 'add_user');
INSERT INTO `auth_permission` VALUES (18, 'Can change user', 5, 'change_user');
INSERT INTO `auth_permission` VALUES (19, 'Can delete user', 5, 'delete_user');
INSERT INTO `auth_permission` VALUES (20, 'Can view user', 5, 'view_user');
INSERT INTO `auth_permission` VALUES (21, 'Can add 声乐作品报名', 6, 'add_submissionvocal');
INSERT INTO `auth_permission` VALUES (22, 'Can change 声乐作品报名', 6, 'change_submissionvocal');
INSERT INTO `auth_permission` VALUES (23, 'Can delete 声乐作品报名', 6, 'delete_submissionvocal');
INSERT INTO `auth_permission` VALUES (24, 'Can view 声乐作品报名', 6, 'view_submissionvocal');
INSERT INTO `auth_permission` VALUES (25, 'Can add 声乐参赛人员', 7, 'add_participantvocal');
INSERT INTO `auth_permission` VALUES (26, 'Can change 声乐参赛人员', 7, 'change_participantvocal');
INSERT INTO `auth_permission` VALUES (27, 'Can delete 声乐参赛人员', 7, 'delete_participantvocal');
INSERT INTO `auth_permission` VALUES (28, 'Can view 声乐参赛人员', 7, 'view_participantvocal');
INSERT INTO `auth_permission` VALUES (29, 'Can add session', 8, 'add_session');
INSERT INTO `auth_permission` VALUES (30, 'Can change session', 8, 'change_session');
INSERT INTO `auth_permission` VALUES (31, 'Can delete session', 8, 'delete_session');
INSERT INTO `auth_permission` VALUES (32, 'Can view session', 8, 'view_session');
INSERT INTO `auth_permission` VALUES (33, 'Can add 书法作品形式', 9, 'add_calligraphytype');
INSERT INTO `auth_permission` VALUES (34, 'Can change 书法作品形式', 9, 'change_calligraphytype');
INSERT INTO `auth_permission` VALUES (35, 'Can delete 书法作品形式', 9, 'delete_calligraphytype');
INSERT INTO `auth_permission` VALUES (36, 'Can view 书法作品形式', 9, 'view_calligraphytype');
INSERT INTO `auth_permission` VALUES (37, 'Can add 组别', 10, 'add_groupcategory');
INSERT INTO `auth_permission` VALUES (38, 'Can change 组别', 10, 'change_groupcategory');
INSERT INTO `auth_permission` VALUES (39, 'Can delete 组别', 10, 'delete_groupcategory');
INSERT INTO `auth_permission` VALUES (40, 'Can view 组别', 10, 'view_groupcategory');
INSERT INTO `auth_permission` VALUES (41, 'Can add 书法作品报名', 11, 'add_submissioncalligraphy');
INSERT INTO `auth_permission` VALUES (42, 'Can change 书法作品报名', 11, 'change_submissioncalligraphy');
INSERT INTO `auth_permission` VALUES (43, 'Can delete 书法作品报名', 11, 'delete_submissioncalligraphy');
INSERT INTO `auth_permission` VALUES (44, 'Can view 书法作品报名', 11, 'view_submissioncalligraphy');
INSERT INTO `auth_permission` VALUES (45, 'Can add 书法参赛人员', 12, 'add_participantcalligraphy');
INSERT INTO `auth_permission` VALUES (46, 'Can change 书法参赛人员', 12, 'change_participantcalligraphy');
INSERT INTO `auth_permission` VALUES (47, 'Can delete 书法参赛人员', 12, 'delete_participantcalligraphy');
INSERT INTO `auth_permission` VALUES (48, 'Can view 书法参赛人员', 12, 'view_participantcalligraphy');
INSERT INTO `auth_permission` VALUES (49, 'Can add 作品形式', 13, 'add_artworktype');
INSERT INTO `auth_permission` VALUES (50, 'Can change 作品形式', 13, 'change_artworktype');
INSERT INTO `auth_permission` VALUES (51, 'Can delete 作品形式', 13, 'delete_artworktype');
INSERT INTO `auth_permission` VALUES (52, 'Can view 作品形式', 13, 'view_artworktype');
INSERT INTO `auth_permission` VALUES (53, 'Can add 绘画作品报名', 14, 'add_submissionpainting');
INSERT INTO `auth_permission` VALUES (54, 'Can change 绘画作品报名', 14, 'change_submissionpainting');
INSERT INTO `auth_permission` VALUES (55, 'Can delete 绘画作品报名', 14, 'delete_submissionpainting');
INSERT INTO `auth_permission` VALUES (56, 'Can view 绘画作品报名', 14, 'view_submissionpainting');
INSERT INTO `auth_permission` VALUES (57, 'Can add 绘画参赛人员', 15, 'add_participantpainting');
INSERT INTO `auth_permission` VALUES (58, 'Can change 绘画参赛人员', 15, 'change_participantpainting');
INSERT INTO `auth_permission` VALUES (59, 'Can delete 绘画参赛人员', 15, 'delete_participantpainting');
INSERT INTO `auth_permission` VALUES (60, 'Can view 绘画参赛人员', 15, 'view_participantpainting');
INSERT INTO `auth_permission` VALUES (61, 'Can add 工作坊类别', 16, 'add_workshopcategory');
INSERT INTO `auth_permission` VALUES (62, 'Can change 工作坊类别', 16, 'change_workshopcategory');
INSERT INTO `auth_permission` VALUES (63, 'Can delete 工作坊类别', 16, 'delete_workshopcategory');
INSERT INTO `auth_permission` VALUES (64, 'Can view 工作坊类别', 16, 'view_workshopcategory');
INSERT INTO `auth_permission` VALUES (65, 'Can add 艺术实践工作坊报名', 17, 'add_submissionworkshop');
INSERT INTO `auth_permission` VALUES (66, 'Can change 艺术实践工作坊报名', 17, 'change_submissionworkshop');
INSERT INTO `auth_permission` VALUES (67, 'Can delete 艺术实践工作坊报名', 17, 'delete_submissionworkshop');
INSERT INTO `auth_permission` VALUES (68, 'Can view 艺术实践工作坊报名', 17, 'view_submissionworkshop');
INSERT INTO `auth_permission` VALUES (69, 'Can add 带队教师', 18, 'add_participantteacher');
INSERT INTO `auth_permission` VALUES (70, 'Can change 带队教师', 18, 'change_participantteacher');
INSERT INTO `auth_permission` VALUES (71, 'Can delete 带队教师', 18, 'delete_participantteacher');
INSERT INTO `auth_permission` VALUES (72, 'Can view 带队教师', 18, 'view_participantteacher');
INSERT INTO `auth_permission` VALUES (73, 'Can add 学生', 19, 'add_participantstudent');
INSERT INTO `auth_permission` VALUES (74, 'Can change 学生', 19, 'change_participantstudent');
INSERT INTO `auth_permission` VALUES (75, 'Can delete 学生', 19, 'delete_participantstudent');
INSERT INTO `auth_permission` VALUES (76, 'Can view 学生', 19, 'view_participantstudent');
INSERT INTO `auth_permission` VALUES (77, 'Can add 优秀成果类别', 20, 'add_achievementcategory');
INSERT INTO `auth_permission` VALUES (78, 'Can change 优秀成果类别', 20, 'change_achievementcategory');
INSERT INTO `auth_permission` VALUES (79, 'Can delete 优秀成果类别', 20, 'delete_achievementcategory');
INSERT INTO `auth_permission` VALUES (80, 'Can view 优秀成果类别', 20, 'view_achievementcategory');
INSERT INTO `auth_permission` VALUES (81, 'Can add 中小学美育改革创新优秀成果', 21, 'add_submissionachievement');
INSERT INTO `auth_permission` VALUES (82, 'Can change 中小学美育改革创新优秀成果', 21, 'change_submissionachievement');
INSERT INTO `auth_permission` VALUES (83, 'Can delete 中小学美育改革创新优秀成果', 21, 'delete_submissionachievement');
INSERT INTO `auth_permission` VALUES (84, 'Can view 中小学美育改革创新优秀成果', 21, 'view_submissionachievement');
INSERT INTO `auth_permission` VALUES (85, 'Can add 表演形式', 22, 'add_instrumentalperformancetype');
INSERT INTO `auth_permission` VALUES (86, 'Can change 表演形式', 22, 'change_instrumentalperformancetype');
INSERT INTO `auth_permission` VALUES (87, 'Can delete 表演形式', 22, 'delete_instrumentalperformancetype');
INSERT INTO `auth_permission` VALUES (88, 'Can view 表演形式', 22, 'view_instrumentalperformancetype');
INSERT INTO `auth_permission` VALUES (89, 'Can add 器乐作品报名', 23, 'add_submissioninstrumental');
INSERT INTO `auth_permission` VALUES (90, 'Can change 器乐作品报名', 23, 'change_submissioninstrumental');
INSERT INTO `auth_permission` VALUES (91, 'Can delete 器乐作品报名', 23, 'delete_submissioninstrumental');
INSERT INTO `auth_permission` VALUES (92, 'Can view 器乐作品报名', 23, 'view_submissioninstrumental');
INSERT INTO `auth_permission` VALUES (93, 'Can add 指导教师（器乐）', 24, 'add_participantteacherinstrumental');
INSERT INTO `auth_permission` VALUES (94, 'Can change 指导教师（器乐）', 24, 'change_participantteacherinstrumental');
INSERT INTO `auth_permission` VALUES (95, 'Can delete 指导教师（器乐）', 24, 'delete_participantteacherinstrumental');
INSERT INTO `auth_permission` VALUES (96, 'Can view 指导教师（器乐）', 24, 'view_participantteacherinstrumental');
INSERT INTO `auth_permission` VALUES (97, 'Can add 参展学生（器乐）', 25, 'add_participantstudentinstrumental');
INSERT INTO `auth_permission` VALUES (98, 'Can change 参展学生（器乐）', 25, 'change_participantstudentinstrumental');
INSERT INTO `auth_permission` VALUES (99, 'Can delete 参展学生（器乐）', 25, 'delete_participantstudentinstrumental');
INSERT INTO `auth_permission` VALUES (100, 'Can view 参展学生（器乐）', 25, 'view_participantstudentinstrumental');
INSERT INTO `auth_permission` VALUES (101, 'Can add 表演形式', 26, 'add_danceperformancetype');
INSERT INTO `auth_permission` VALUES (102, 'Can change 表演形式', 26, 'change_danceperformancetype');
INSERT INTO `auth_permission` VALUES (103, 'Can delete 表演形式', 26, 'delete_danceperformancetype');
INSERT INTO `auth_permission` VALUES (104, 'Can view 表演形式', 26, 'view_danceperformancetype');
INSERT INTO `auth_permission` VALUES (105, 'Can add 舞蹈作品报名', 27, 'add_submissiondance');
INSERT INTO `auth_permission` VALUES (106, 'Can change 舞蹈作品报名', 27, 'change_submissiondance');
INSERT INTO `auth_permission` VALUES (107, 'Can delete 舞蹈作品报名', 27, 'delete_submissiondance');
INSERT INTO `auth_permission` VALUES (108, 'Can view 舞蹈作品报名', 27, 'view_submissiondance');
INSERT INTO `auth_permission` VALUES (109, 'Can add 指导教师（舞蹈）', 28, 'add_participantteacherdance');
INSERT INTO `auth_permission` VALUES (110, 'Can change 指导教师（舞蹈）', 28, 'change_participantteacherdance');
INSERT INTO `auth_permission` VALUES (111, 'Can delete 指导教师（舞蹈）', 28, 'delete_participantteacherdance');
INSERT INTO `auth_permission` VALUES (112, 'Can view 指导教师（舞蹈）', 28, 'view_participantteacherdance');
INSERT INTO `auth_permission` VALUES (113, 'Can add 参展学生（舞蹈）', 29, 'add_participantstudentdance');
INSERT INTO `auth_permission` VALUES (114, 'Can change 参展学生（舞蹈）', 29, 'change_participantstudentdance');
INSERT INTO `auth_permission` VALUES (115, 'Can delete 参展学生（舞蹈）', 29, 'delete_participantstudentdance');
INSERT INTO `auth_permission` VALUES (116, 'Can view 参展学生（舞蹈）', 29, 'view_participantstudentdance');
INSERT INTO `auth_permission` VALUES (117, 'Can add 表演形式', 30, 'add_dramaperformancetype');
INSERT INTO `auth_permission` VALUES (118, 'Can change 表演形式', 30, 'change_dramaperformancetype');
INSERT INTO `auth_permission` VALUES (119, 'Can delete 表演形式', 30, 'delete_dramaperformancetype');
INSERT INTO `auth_permission` VALUES (120, 'Can view 表演形式', 30, 'view_dramaperformancetype');
INSERT INTO `auth_permission` VALUES (121, 'Can add 戏曲作品报名', 31, 'add_submissiondrama');
INSERT INTO `auth_permission` VALUES (122, 'Can change 戏曲作品报名', 31, 'change_submissiondrama');
INSERT INTO `auth_permission` VALUES (123, 'Can delete 戏曲作品报名', 31, 'delete_submissiondrama');
INSERT INTO `auth_permission` VALUES (124, 'Can view 戏曲作品报名', 31, 'view_submissiondrama');
INSERT INTO `auth_permission` VALUES (125, 'Can add 指导教师/老师伴奏（戏曲）', 32, 'add_participantteacherdrama');
INSERT INTO `auth_permission` VALUES (126, 'Can change 指导教师/老师伴奏（戏曲）', 32, 'change_participantteacherdrama');
INSERT INTO `auth_permission` VALUES (127, 'Can delete 指导教师/老师伴奏（戏曲）', 32, 'delete_participantteacherdrama');
INSERT INTO `auth_permission` VALUES (128, 'Can view 指导教师/老师伴奏（戏曲）', 32, 'view_participantteacherdrama');
INSERT INTO `auth_permission` VALUES (129, 'Can add 参展学生/学生伴奏（戏曲）', 33, 'add_participantstudentdrama');
INSERT INTO `auth_permission` VALUES (130, 'Can change 参展学生/学生伴奏（戏曲）', 33, 'change_participantstudentdrama');
INSERT INTO `auth_permission` VALUES (131, 'Can delete 参展学生/学生伴奏（戏曲）', 33, 'delete_participantstudentdrama');
INSERT INTO `auth_permission` VALUES (132, 'Can view 参展学生/学生伴奏（戏曲）', 33, 'view_participantstudentdrama');
INSERT INTO `auth_permission` VALUES (133, 'Can add 表演形式', 34, 'add_recitationperformancetype');
INSERT INTO `auth_permission` VALUES (134, 'Can change 表演形式', 34, 'change_recitationperformancetype');
INSERT INTO `auth_permission` VALUES (135, 'Can delete 表演形式', 34, 'delete_recitationperformancetype');
INSERT INTO `auth_permission` VALUES (136, 'Can view 表演形式', 34, 'view_recitationperformancetype');
INSERT INTO `auth_permission` VALUES (137, 'Can add 朗诵作品报名', 35, 'add_submissionrecitation');
INSERT INTO `auth_permission` VALUES (138, 'Can change 朗诵作品报名', 35, 'change_submissionrecitation');
INSERT INTO `auth_permission` VALUES (139, 'Can delete 朗诵作品报名', 35, 'delete_submissionrecitation');
INSERT INTO `auth_permission` VALUES (140, 'Can view 朗诵作品报名', 35, 'view_submissionrecitation');
INSERT INTO `auth_permission` VALUES (141, 'Can add 指导教师/老师伴奏（朗诵）', 36, 'add_participantteacherrecitation');
INSERT INTO `auth_permission` VALUES (142, 'Can change 指导教师/老师伴奏（朗诵）', 36, 'change_participantteacherrecitation');
INSERT INTO `auth_permission` VALUES (143, 'Can delete 指导教师/老师伴奏（朗诵）', 36, 'delete_participantteacherrecitation');
INSERT INTO `auth_permission` VALUES (144, 'Can view 指导教师/老师伴奏（朗诵）', 36, 'view_participantteacherrecitation');
INSERT INTO `auth_permission` VALUES (145, 'Can add 参展学生/学生伴奏（朗诵）', 37, 'add_participantstudentrecitation');
INSERT INTO `auth_permission` VALUES (146, 'Can change 参展学生/学生伴奏（朗诵）', 37, 'change_participantstudentrecitation');
INSERT INTO `auth_permission` VALUES (147, 'Can delete 参展学生/学生伴奏（朗诵）', 37, 'delete_participantstudentrecitation');
INSERT INTO `auth_permission` VALUES (148, 'Can view 参展学生/学生伴奏（朗诵）', 37, 'view_participantstudentrecitation');
INSERT INTO `auth_permission` VALUES (149, 'Can add 作品形式', 38, 'add_filmworktype');
INSERT INTO `auth_permission` VALUES (150, 'Can change 作品形式', 38, 'change_filmworktype');
INSERT INTO `auth_permission` VALUES (151, 'Can delete 作品形式', 38, 'delete_filmworktype');
INSERT INTO `auth_permission` VALUES (152, 'Can view 作品形式', 38, 'view_filmworktype');
INSERT INTO `auth_permission` VALUES (153, 'Can add 影视作品报名', 39, 'add_submissionfilm');
INSERT INTO `auth_permission` VALUES (154, 'Can change 影视作品报名', 39, 'change_submissionfilm');
INSERT INTO `auth_permission` VALUES (155, 'Can delete 影视作品报名', 39, 'delete_submissionfilm');
INSERT INTO `auth_permission` VALUES (156, 'Can view 影视作品报名', 39, 'view_submissionfilm');
INSERT INTO `auth_permission` VALUES (157, 'Can add 影视作品作者', 40, 'add_participantauthorfilm');
INSERT INTO `auth_permission` VALUES (158, 'Can change 影视作品作者', 40, 'change_participantauthorfilm');
INSERT INTO `auth_permission` VALUES (159, 'Can delete 影视作品作者', 40, 'delete_participantauthorfilm');
INSERT INTO `auth_permission` VALUES (160, 'Can view 影视作品作者', 40, 'view_participantauthorfilm');
INSERT INTO `auth_permission` VALUES (161, 'Can add 作品类型', 41, 'add_craftworkcategory');
INSERT INTO `auth_permission` VALUES (162, 'Can change 作品类型', 41, 'change_craftworkcategory');
INSERT INTO `auth_permission` VALUES (163, 'Can delete 作品类型', 41, 'delete_craftworkcategory');
INSERT INTO `auth_permission` VALUES (164, 'Can view 作品类型', 41, 'view_craftworkcategory');
INSERT INTO `auth_permission` VALUES (165, 'Can add 作品形式', 42, 'add_craftworktype');
INSERT INTO `auth_permission` VALUES (166, 'Can change 作品形式', 42, 'change_craftworktype');
INSERT INTO `auth_permission` VALUES (167, 'Can delete 作品形式', 42, 'delete_craftworktype');
INSERT INTO `auth_permission` VALUES (168, 'Can view 作品形式', 42, 'view_craftworktype');
INSERT INTO `auth_permission` VALUES (169, 'Can add 手工艺制作报名', 43, 'add_submissioncraft');
INSERT INTO `auth_permission` VALUES (170, 'Can change 手工艺制作报名', 43, 'change_submissioncraft');
INSERT INTO `auth_permission` VALUES (171, 'Can delete 手工艺制作报名', 43, 'delete_submissioncraft');
INSERT INTO `auth_permission` VALUES (172, 'Can view 手工艺制作报名', 43, 'view_submissioncraft');
INSERT INTO `auth_permission` VALUES (173, 'Can add 手工艺制作作者', 44, 'add_participantauthorcraft');
INSERT INTO `auth_permission` VALUES (174, 'Can change 手工艺制作作者', 44, 'change_participantauthorcraft');
INSERT INTO `auth_permission` VALUES (175, 'Can delete 手工艺制作作者', 44, 'delete_participantauthorcraft');
INSERT INTO `auth_permission` VALUES (176, 'Can view 手工艺制作作者', 44, 'view_participantauthorcraft');
INSERT INTO `auth_permission` VALUES (177, 'Can add 页面公告', 45, 'add_pagenotice');
INSERT INTO `auth_permission` VALUES (178, 'Can change 页面公告', 45, 'change_pagenotice');
INSERT INTO `auth_permission` VALUES (179, 'Can delete 页面公告', 45, 'delete_pagenotice');
INSERT INTO `auth_permission` VALUES (180, 'Can view 页面公告', 45, 'view_pagenotice');
INSERT INTO `auth_permission` VALUES (181, 'Can add 操作日志', 46, 'add_logrecord');
INSERT INTO `auth_permission` VALUES (182, 'Can change 操作日志', 46, 'change_logrecord');
INSERT INTO `auth_permission` VALUES (183, 'Can delete 操作日志', 46, 'delete_logrecord');
INSERT INTO `auth_permission` VALUES (184, 'Can view 操作日志', 46, 'view_logrecord');
INSERT INTO `auth_permission` VALUES (185, 'Can add 登录尝试记录', 47, 'add_loginattempt');
INSERT INTO `auth_permission` VALUES (186, 'Can change 登录尝试记录', 47, 'change_loginattempt');
INSERT INTO `auth_permission` VALUES (187, 'Can delete 登录尝试记录', 47, 'delete_loginattempt');
INSERT INTO `auth_permission` VALUES (188, 'Can view 登录尝试记录', 47, 'view_loginattempt');
INSERT INTO `auth_permission` VALUES (189, '添加日志记录', 48, 'add_logrecord');
INSERT INTO `auth_permission` VALUES (190, '修改日志记录', 48, 'change_logrecord');
INSERT INTO `auth_permission` VALUES (191, '删除日志记录', 48, 'delete_logrecord');
INSERT INTO `auth_permission` VALUES (192, '查看日志记录', 48, 'view_logrecord');
INSERT INTO `auth_permission` VALUES (193, '审核申报', 5, 'review_application');
INSERT INTO `auth_permission` VALUES (194, '批量创建账户', 5, 'bulk_create_users');
INSERT INTO `auth_permission` VALUES (195, '重置密码', 5, 'reset_any_password');
INSERT INTO `auth_permission` VALUES (196, '查看所有日志', 5, 'view_all_logs');
INSERT INTO `auth_permission` VALUES (198, '导出日志', 48, 'export_logs');
INSERT INTO `auth_permission` VALUES (199, '筛选日志', 48, 'filter_logs');
INSERT INTO `auth_permission` VALUES (200, 'Can add 绘画作品形式', 49, 'add_artworktype');
INSERT INTO `auth_permission` VALUES (201, 'Can change 绘画作品形式', 49, 'change_artworktype');
INSERT INTO `auth_permission` VALUES (202, 'Can delete 绘画作品形式', 49, 'delete_artworktype');
INSERT INTO `auth_permission` VALUES (203, 'Can view 绘画作品形式', 49, 'view_artworktype');
INSERT INTO `auth_permission` VALUES (204, 'Can add 书法作品形式', 50, 'add_calligraphytype');
INSERT INTO `auth_permission` VALUES (205, 'Can change 书法作品形式', 50, 'change_calligraphytype');
INSERT INTO `auth_permission` VALUES (206, 'Can delete 书法作品形式', 50, 'delete_calligraphytype');
INSERT INTO `auth_permission` VALUES (207, 'Can view 书法作品形式', 50, 'view_calligraphytype');
INSERT INTO `auth_permission` VALUES (208, 'Can add 竞赛配置', 51, 'add_competitionconfig');
INSERT INTO `auth_permission` VALUES (209, 'Can change 竞赛配置', 51, 'change_competitionconfig');
INSERT INTO `auth_permission` VALUES (210, 'Can delete 竞赛配置', 51, 'delete_competitionconfig');
INSERT INTO `auth_permission` VALUES (211, 'Can view 竞赛配置', 51, 'view_competitionconfig');
INSERT INTO `auth_permission` VALUES (212, 'Can add 手工艺作品类型', 52, 'add_craftworkcategory');
INSERT INTO `auth_permission` VALUES (213, 'Can change 手工艺作品类型', 52, 'change_craftworkcategory');
INSERT INTO `auth_permission` VALUES (214, 'Can delete 手工艺作品类型', 52, 'delete_craftworkcategory');
INSERT INTO `auth_permission` VALUES (215, 'Can view 手工艺作品类型', 52, 'view_craftworkcategory');
INSERT INTO `auth_permission` VALUES (216, 'Can add 手工艺作品形式', 53, 'add_craftworktype');
INSERT INTO `auth_permission` VALUES (217, 'Can change 手工艺作品形式', 53, 'change_craftworktype');
INSERT INTO `auth_permission` VALUES (218, 'Can delete 手工艺作品形式', 53, 'delete_craftworktype');
INSERT INTO `auth_permission` VALUES (219, 'Can view 手工艺作品形式', 53, 'view_craftworktype');
INSERT INTO `auth_permission` VALUES (220, 'Can add 舞蹈表演形式', 54, 'add_danceperformancetype');
INSERT INTO `auth_permission` VALUES (221, 'Can change 舞蹈表演形式', 54, 'change_danceperformancetype');
INSERT INTO `auth_permission` VALUES (222, 'Can delete 舞蹈表演形式', 54, 'delete_danceperformancetype');
INSERT INTO `auth_permission` VALUES (223, 'Can view 舞蹈表演形式', 54, 'view_danceperformancetype');
INSERT INTO `auth_permission` VALUES (224, 'Can add 戏曲表演形式', 55, 'add_dramaperformancetype');
INSERT INTO `auth_permission` VALUES (225, 'Can change 戏曲表演形式', 55, 'change_dramaperformancetype');
INSERT INTO `auth_permission` VALUES (226, 'Can delete 戏曲表演形式', 55, 'delete_dramaperformancetype');
INSERT INTO `auth_permission` VALUES (227, 'Can view 戏曲表演形式', 55, 'view_dramaperformancetype');
INSERT INTO `auth_permission` VALUES (228, 'Can add 影视作品形式', 56, 'add_filmworktype');
INSERT INTO `auth_permission` VALUES (229, 'Can change 影视作品形式', 56, 'change_filmworktype');
INSERT INTO `auth_permission` VALUES (230, 'Can delete 影视作品形式', 56, 'delete_filmworktype');
INSERT INTO `auth_permission` VALUES (231, 'Can view 影视作品形式', 56, 'view_filmworktype');
INSERT INTO `auth_permission` VALUES (232, 'Can add 组别', 57, 'add_groupcategory');
INSERT INTO `auth_permission` VALUES (233, 'Can change 组别', 57, 'change_groupcategory');
INSERT INTO `auth_permission` VALUES (234, 'Can delete 组别', 57, 'delete_groupcategory');
INSERT INTO `auth_permission` VALUES (235, 'Can view 组别', 57, 'view_groupcategory');
INSERT INTO `auth_permission` VALUES (236, 'Can add 器乐表演形式', 58, 'add_instrumentalperformancetype');
INSERT INTO `auth_permission` VALUES (237, 'Can change 器乐表演形式', 58, 'change_instrumentalperformancetype');
INSERT INTO `auth_permission` VALUES (238, 'Can delete 器乐表演形式', 58, 'delete_instrumentalperformancetype');
INSERT INTO `auth_permission` VALUES (239, 'Can view 器乐表演形式', 58, 'view_instrumentalperformancetype');
INSERT INTO `auth_permission` VALUES (240, 'Can add 朗诵表演形式', 59, 'add_recitationperformancetype');
INSERT INTO `auth_permission` VALUES (241, 'Can change 朗诵表演形式', 59, 'change_recitationperformancetype');
INSERT INTO `auth_permission` VALUES (242, 'Can delete 朗诵表演形式', 59, 'delete_recitationperformancetype');
INSERT INTO `auth_permission` VALUES (243, 'Can view 朗诵表演形式', 59, 'view_recitationperformancetype');
INSERT INTO `auth_permission` VALUES (244, 'Can add 声乐表演形式', 60, 'add_vocalperformanceform');
INSERT INTO `auth_permission` VALUES (245, 'Can change 声乐表演形式', 60, 'change_vocalperformanceform');
INSERT INTO `auth_permission` VALUES (246, 'Can delete 声乐表演形式', 60, 'delete_vocalperformanceform');
INSERT INTO `auth_permission` VALUES (247, 'Can view 声乐表演形式', 60, 'view_vocalperformanceform');
INSERT INTO `auth_permission` VALUES (248, 'Can add 工作坊类别', 61, 'add_workshopcategory');
INSERT INTO `auth_permission` VALUES (249, 'Can change 工作坊类别', 61, 'change_workshopcategory');
INSERT INTO `auth_permission` VALUES (250, 'Can delete 工作坊类别', 61, 'delete_workshopcategory');
INSERT INTO `auth_permission` VALUES (251, 'Can view 工作坊类别', 61, 'view_workshopcategory');
INSERT INTO `auth_permission` VALUES (252, 'Can add 优秀成果类别', 62, 'add_achievementcategory');
INSERT INTO `auth_permission` VALUES (253, 'Can change 优秀成果类别', 62, 'change_achievementcategory');
INSERT INTO `auth_permission` VALUES (254, 'Can delete 优秀成果类别', 62, 'delete_achievementcategory');
INSERT INTO `auth_permission` VALUES (255, 'Can view 优秀成果类别', 62, 'view_achievementcategory');
INSERT INTO `auth_permission` VALUES (256, 'Can add Token', 63, 'add_token');
INSERT INTO `auth_permission` VALUES (257, 'Can change Token', 63, 'change_token');
INSERT INTO `auth_permission` VALUES (258, 'Can delete Token', 63, 'delete_token');
INSERT INTO `auth_permission` VALUES (259, 'Can view Token', 63, 'view_token');
INSERT INTO `auth_permission` VALUES (260, 'Can add token', 64, 'add_tokenproxy');
INSERT INTO `auth_permission` VALUES (261, 'Can change token', 64, 'change_tokenproxy');
INSERT INTO `auth_permission` VALUES (262, 'Can delete token', 64, 'delete_tokenproxy');
INSERT INTO `auth_permission` VALUES (263, 'Can view token', 64, 'view_tokenproxy');

-- ----------------------------
-- Table structure for authtoken_token
-- ----------------------------
DROP TABLE IF EXISTS `authtoken_token`;
CREATE TABLE `authtoken_token`  (
  `key` varchar(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `created` datetime(6) NOT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`key`) USING BTREE,
  UNIQUE INDEX `user_id`(`user_id` ASC) USING BTREE,
  CONSTRAINT `authtoken_token_user_id_35299eff_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of authtoken_token
-- ----------------------------
INSERT INTO `authtoken_token` VALUES ('afe99e430ec0d85327877812dba22930ea1f7e83', '2025-11-07 04:06:25.808840', 3);
INSERT INTO `authtoken_token` VALUES ('d59e49831b33ea034457568d45c4ea585d8a454e', '2025-11-07 02:14:52.681066', 1);
INSERT INTO `authtoken_token` VALUES ('ea1863b04cba7795c80c0b77163aec9006b21893', '2025-11-10 11:13:50.263364', 4);

-- ----------------------------
-- Table structure for calligraphy_types
-- ----------------------------
DROP TABLE IF EXISTS `calligraphy_types`;
CREATE TABLE `calligraphy_types`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '书法作品形式配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of calligraphy_types
-- ----------------------------
INSERT INTO `calligraphy_types` VALUES (1, 'seal character', '篆书', 1);
INSERT INTO `calligraphy_types` VALUES (2, 'official script', '隶书', 1);

-- ----------------------------
-- Table structure for craft_work_categories
-- ----------------------------
DROP TABLE IF EXISTS `craft_work_categories`;
CREATE TABLE `craft_work_categories`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '手工艺作品类型配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of craft_work_categories
-- ----------------------------
INSERT INTO `craft_work_categories` VALUES (1, 'paper cutting', '剪纸', 1);
INSERT INTO `craft_work_categories` VALUES (2, 'embroidery', '刺绣', 1);

-- ----------------------------
-- Table structure for craft_work_types
-- ----------------------------
DROP TABLE IF EXISTS `craft_work_types`;
CREATE TABLE `craft_work_types`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '手工艺作品形式配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of craft_work_types
-- ----------------------------
INSERT INTO `craft_work_types` VALUES (1, 'plane', '平面形式', 1);
INSERT INTO `craft_work_types` VALUES (2, 'stereoscopic', '立体设计', 1);

-- ----------------------------
-- Table structure for dance_performance_types
-- ----------------------------
DROP TABLE IF EXISTS `dance_performance_types`;
CREATE TABLE `dance_performance_types`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '舞蹈表演形式配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of dance_performance_types
-- ----------------------------
INSERT INTO `dance_performance_types` VALUES (1, '1', '独舞', 1);
INSERT INTO `dance_performance_types` VALUES (2, '2', '群舞', 0);

-- ----------------------------
-- Table structure for django_admin_log
-- ----------------------------
DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE `django_admin_log`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `object_repr` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `content_type_id` int NULL DEFAULT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `django_admin_log_content_type_id_c4bce8eb_fk_django_co`(`content_type_id` ASC) USING BTREE,
  INDEX `django_admin_log_user_id_c564eba6_fk_users_user_id`(`user_id` ASC) USING BTREE,
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `django_admin_log_chk_1` CHECK (`action_flag` >= 0)
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of django_admin_log
-- ----------------------------

-- ----------------------------
-- Table structure for django_content_type
-- ----------------------------
DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE `django_content_type`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '应用标签，标识模型所属的Django应用',
  `model` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '模型名称，标识应用中的具体模型类',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `django_content_type_app_label_model_76bd3d3b_uniq`(`app_label` ASC, `model` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 65 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '内容类型表，存储Django应用中的模型类型信息，是权限系统和内容管理的基础' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of django_content_type
-- ----------------------------
INSERT INTO `django_content_type` VALUES (1, 'admin', 'logentry');
INSERT INTO `django_content_type` VALUES (48, 'audit_logs', 'logrecord');
INSERT INTO `django_content_type` VALUES (3, 'auth', 'group');
INSERT INTO `django_content_type` VALUES (2, 'auth', 'permission');
INSERT INTO `django_content_type` VALUES (63, 'authtoken', 'token');
INSERT INTO `django_content_type` VALUES (64, 'authtoken', 'tokenproxy');
INSERT INTO `django_content_type` VALUES (62, 'competition_configs', 'achievementcategory');
INSERT INTO `django_content_type` VALUES (49, 'competition_configs', 'artworktype');
INSERT INTO `django_content_type` VALUES (50, 'competition_configs', 'calligraphytype');
INSERT INTO `django_content_type` VALUES (51, 'competition_configs', 'competitionconfig');
INSERT INTO `django_content_type` VALUES (52, 'competition_configs', 'craftworkcategory');
INSERT INTO `django_content_type` VALUES (53, 'competition_configs', 'craftworktype');
INSERT INTO `django_content_type` VALUES (54, 'competition_configs', 'danceperformancetype');
INSERT INTO `django_content_type` VALUES (55, 'competition_configs', 'dramaperformancetype');
INSERT INTO `django_content_type` VALUES (56, 'competition_configs', 'filmworktype');
INSERT INTO `django_content_type` VALUES (57, 'competition_configs', 'groupcategory');
INSERT INTO `django_content_type` VALUES (58, 'competition_configs', 'instrumentalperformancetype');
INSERT INTO `django_content_type` VALUES (59, 'competition_configs', 'recitationperformancetype');
INSERT INTO `django_content_type` VALUES (60, 'competition_configs', 'vocalperformanceform');
INSERT INTO `django_content_type` VALUES (61, 'competition_configs', 'workshopcategory');
INSERT INTO `django_content_type` VALUES (4, 'contenttypes', 'contenttype');
INSERT INTO `django_content_type` VALUES (8, 'sessions', 'session');
INSERT INTO `django_content_type` VALUES (20, 'submissions', 'achievementcategory');
INSERT INTO `django_content_type` VALUES (13, 'submissions', 'artworktype');
INSERT INTO `django_content_type` VALUES (9, 'submissions', 'calligraphytype');
INSERT INTO `django_content_type` VALUES (41, 'submissions', 'craftworkcategory');
INSERT INTO `django_content_type` VALUES (42, 'submissions', 'craftworktype');
INSERT INTO `django_content_type` VALUES (26, 'submissions', 'danceperformancetype');
INSERT INTO `django_content_type` VALUES (30, 'submissions', 'dramaperformancetype');
INSERT INTO `django_content_type` VALUES (38, 'submissions', 'filmworktype');
INSERT INTO `django_content_type` VALUES (10, 'submissions', 'groupcategory');
INSERT INTO `django_content_type` VALUES (22, 'submissions', 'instrumentalperformancetype');
INSERT INTO `django_content_type` VALUES (45, 'submissions', 'pagenotice');
INSERT INTO `django_content_type` VALUES (44, 'submissions', 'participantauthorcraft');
INSERT INTO `django_content_type` VALUES (40, 'submissions', 'participantauthorfilm');
INSERT INTO `django_content_type` VALUES (12, 'submissions', 'participantcalligraphy');
INSERT INTO `django_content_type` VALUES (15, 'submissions', 'participantpainting');
INSERT INTO `django_content_type` VALUES (19, 'submissions', 'participantstudent');
INSERT INTO `django_content_type` VALUES (29, 'submissions', 'participantstudentdance');
INSERT INTO `django_content_type` VALUES (33, 'submissions', 'participantstudentdrama');
INSERT INTO `django_content_type` VALUES (25, 'submissions', 'participantstudentinstrumental');
INSERT INTO `django_content_type` VALUES (37, 'submissions', 'participantstudentrecitation');
INSERT INTO `django_content_type` VALUES (18, 'submissions', 'participantteacher');
INSERT INTO `django_content_type` VALUES (28, 'submissions', 'participantteacherdance');
INSERT INTO `django_content_type` VALUES (32, 'submissions', 'participantteacherdrama');
INSERT INTO `django_content_type` VALUES (24, 'submissions', 'participantteacherinstrumental');
INSERT INTO `django_content_type` VALUES (36, 'submissions', 'participantteacherrecitation');
INSERT INTO `django_content_type` VALUES (7, 'submissions', 'participantvocal');
INSERT INTO `django_content_type` VALUES (34, 'submissions', 'recitationperformancetype');
INSERT INTO `django_content_type` VALUES (21, 'submissions', 'submissionachievement');
INSERT INTO `django_content_type` VALUES (11, 'submissions', 'submissioncalligraphy');
INSERT INTO `django_content_type` VALUES (43, 'submissions', 'submissioncraft');
INSERT INTO `django_content_type` VALUES (27, 'submissions', 'submissiondance');
INSERT INTO `django_content_type` VALUES (31, 'submissions', 'submissiondrama');
INSERT INTO `django_content_type` VALUES (39, 'submissions', 'submissionfilm');
INSERT INTO `django_content_type` VALUES (23, 'submissions', 'submissioninstrumental');
INSERT INTO `django_content_type` VALUES (14, 'submissions', 'submissionpainting');
INSERT INTO `django_content_type` VALUES (35, 'submissions', 'submissionrecitation');
INSERT INTO `django_content_type` VALUES (6, 'submissions', 'submissionvocal');
INSERT INTO `django_content_type` VALUES (17, 'submissions', 'submissionworkshop');
INSERT INTO `django_content_type` VALUES (16, 'submissions', 'workshopcategory');
INSERT INTO `django_content_type` VALUES (46, 'system_logs', 'logrecord');
INSERT INTO `django_content_type` VALUES (47, 'users', 'loginattempt');
INSERT INTO `django_content_type` VALUES (5, 'users', 'user');

-- ----------------------------
-- Table structure for django_migrations
-- ----------------------------
DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE `django_migrations`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '应用名称：执行迁移的Django应用名称，如users、logs等',
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '迁移名称：迁移文件的名称，不包含.py扩展名',
  `applied` datetime(6) NOT NULL COMMENT '应用时间：该迁移被应用到数据库的时间',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 70 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of django_migrations
-- ----------------------------
INSERT INTO `django_migrations` VALUES (1, 'contenttypes', '0001_initial', '2025-11-01 11:32:40.213946');
INSERT INTO `django_migrations` VALUES (2, 'contenttypes', '0002_remove_content_type_name', '2025-11-01 11:32:40.278351');
INSERT INTO `django_migrations` VALUES (3, 'auth', '0001_initial', '2025-11-01 11:32:40.528377');
INSERT INTO `django_migrations` VALUES (4, 'auth', '0002_alter_permission_name_max_length', '2025-11-01 11:32:40.574790');
INSERT INTO `django_migrations` VALUES (5, 'auth', '0003_alter_user_email_max_length', '2025-11-01 11:32:40.579793');
INSERT INTO `django_migrations` VALUES (6, 'auth', '0004_alter_user_username_opts', '2025-11-01 11:32:40.585798');
INSERT INTO `django_migrations` VALUES (7, 'auth', '0005_alter_user_last_login_null', '2025-11-01 11:32:40.590820');
INSERT INTO `django_migrations` VALUES (8, 'auth', '0006_require_contenttypes_0002', '2025-11-01 11:32:40.593821');
INSERT INTO `django_migrations` VALUES (9, 'auth', '0007_alter_validators_add_error_messages', '2025-11-01 11:32:40.598821');
INSERT INTO `django_migrations` VALUES (10, 'auth', '0008_alter_user_username_max_length', '2025-11-01 11:32:40.603935');
INSERT INTO `django_migrations` VALUES (11, 'auth', '0009_alter_user_last_name_max_length', '2025-11-01 11:32:40.608454');
INSERT INTO `django_migrations` VALUES (12, 'auth', '0010_alter_group_name_max_length', '2025-11-01 11:32:40.619111');
INSERT INTO `django_migrations` VALUES (13, 'auth', '0011_update_proxy_permissions', '2025-11-01 11:32:40.625128');
INSERT INTO `django_migrations` VALUES (14, 'auth', '0012_alter_user_first_name_max_length', '2025-11-01 11:32:40.630127');
INSERT INTO `django_migrations` VALUES (15, 'users', '0001_initial', '2025-11-01 11:32:40.865251');
INSERT INTO `django_migrations` VALUES (16, 'admin', '0001_initial', '2025-11-01 11:32:40.960195');
INSERT INTO `django_migrations` VALUES (17, 'admin', '0002_logentry_remove_auto_add', '2025-11-01 11:32:40.965715');
INSERT INTO `django_migrations` VALUES (18, 'admin', '0003_logentry_add_action_flag_choices', '2025-11-01 11:32:40.971235');
INSERT INTO `django_migrations` VALUES (21, 'sessions', '0001_initial', '2025-11-02 15:14:48.400646');
INSERT INTO `django_migrations` VALUES (22, 'submissions', '0001_initial', '2025-11-02 15:15:51.138348');
INSERT INTO `django_migrations` VALUES (23, 'submissions', '0002_auto_20251102_2310', '2025-11-02 15:16:22.935558');
INSERT INTO `django_migrations` VALUES (24, 'submissions', '0003_calligraphytype_groupcategory_participantcalligraphy_submissioncalligraphy', '2025-11-02 16:12:17.713329');
INSERT INTO `django_migrations` VALUES (25, 'submissions', '0004_auto_20251102_2354', '2025-11-02 16:21:02.623630');
INSERT INTO `django_migrations` VALUES (27, 'submissions', '0005_artworktype_participantpainting_submissionpainting', '2025-11-02 17:24:41.070092');
INSERT INTO `django_migrations` VALUES (28, 'submissions', '0006_auto_20251103_0119', '2025-11-02 17:24:46.436492');
INSERT INTO `django_migrations` VALUES (29, 'submissions', '0007_participantstudent_participantteacher_submissionworkshop_workshopcategory', '2025-11-02 17:41:35.985685');
INSERT INTO `django_migrations` VALUES (30, 'submissions', '0008_auto_20251103_0138', '2025-11-02 17:41:42.997609');
INSERT INTO `django_migrations` VALUES (32, 'submissions', '0009_achievementcategory_submissionachievement', '2025-11-02 18:02:31.847201');
INSERT INTO `django_migrations` VALUES (33, 'submissions', '0010_auto_20251103_0150', '2025-11-02 18:02:38.712211');
INSERT INTO `django_migrations` VALUES (34, 'submissions', '0011_instrumentalperformancetype_participantstudentinstrumental_participantteacherinstrumental_submission', '2025-11-02 18:38:23.148272');
INSERT INTO `django_migrations` VALUES (35, 'submissions', '0012_auto_20251103_0235', '2025-11-02 18:40:14.363042');
INSERT INTO `django_migrations` VALUES (36, 'submissions', '0013_danceperformancetype_participantstudentdance_participantteacherdance_submissiondance', '2025-11-02 18:49:12.045821');
INSERT INTO `django_migrations` VALUES (37, 'submissions', '0014_auto_20251103_0247', '2025-11-02 18:49:20.717398');
INSERT INTO `django_migrations` VALUES (38, 'submissions', '0015_dramaperformancetype_participantstudentdrama_participantteacherdrama_submissiondrama', '2025-11-02 19:01:33.622165');
INSERT INTO `django_migrations` VALUES (39, 'submissions', '0016_auto_20251103_0300', '2025-11-02 19:01:40.014911');
INSERT INTO `django_migrations` VALUES (40, 'submissions', '0017_participantstudentrecitation_participantteacherrecitation_recitationperformancetype_submissionrecita', '2025-11-02 19:09:15.908570');
INSERT INTO `django_migrations` VALUES (41, 'submissions', '0018_auto_20251103_0307', '2025-11-02 19:09:21.558599');
INSERT INTO `django_migrations` VALUES (42, 'submissions', '0019_filmworktype_participantauthorfilm_submissionfilm', '2025-11-02 19:15:30.514183');
INSERT INTO `django_migrations` VALUES (43, 'submissions', '0020_auto_20251103_0314', '2025-11-02 19:15:37.121374');
INSERT INTO `django_migrations` VALUES (44, 'submissions', '0021_craftworkcategory_craftworktype_participantauthorcraft_submissioncraft', '2025-11-02 19:28:39.746066');
INSERT INTO `django_migrations` VALUES (45, 'submissions', '0022_auto_20251103_0322', '2025-11-02 19:28:48.465234');
INSERT INTO `django_migrations` VALUES (46, 'submissions', '0023_pagenotice', '2025-11-02 20:07:22.668096');
INSERT INTO `django_migrations` VALUES (48, 'system_logs', '0001_initial', '2025-11-03 05:15:06.691659');
INSERT INTO `django_migrations` VALUES (50, 'submissions', '0024_auto_20251103_1232', '2025-11-03 09:35:09.978281');
INSERT INTO `django_migrations` VALUES (51, 'submissions', '0025_auto_20251103_1744', '2025-11-03 09:45:41.659503');
INSERT INTO `django_migrations` VALUES (52, 'system_logs', '0002_logrecord_ip_address', '2025-11-05 13:40:08.553019');
INSERT INTO `django_migrations` VALUES (53, 'audit_logs', '0001_initial', '2025-11-06 11:56:59.823991');
INSERT INTO `django_migrations` VALUES (54, 'audit_logs', '0002_logrecord_ip_address', '2025-11-06 11:56:59.830413');
INSERT INTO `django_migrations` VALUES (55, 'users', '0002_remove_user_role', '2025-11-06 12:02:08.928803');
INSERT INTO `django_migrations` VALUES (56, 'competition_configs', '0001_initial', '2025-11-06 13:32:48.821157');
INSERT INTO `django_migrations` VALUES (57, 'submissions', '0026_add_parent_category', '2025-11-06 13:41:44.955962');
INSERT INTO `django_migrations` VALUES (58, 'authtoken', '0001_initial', '2025-11-06 17:00:01.858002');
INSERT INTO `django_migrations` VALUES (59, 'authtoken', '0002_auto_20160226_1747', '2025-11-06 17:00:01.911517');
INSERT INTO `django_migrations` VALUES (60, 'authtoken', '0003_tokenproxy', '2025-11-06 17:00:01.918289');
INSERT INTO `django_migrations` VALUES (61, 'users', '0003_auto_20251107_0132', '2025-11-06 17:32:45.088606');
INSERT INTO `django_migrations` VALUES (62, 'submissions', '0027_fix_vocal_foreign_keys', '2025-11-06 17:56:02.678349');
INSERT INTO `django_migrations` VALUES (63, 'submissions', '0028_fix_missing_foreign_keys', '2025-11-06 17:56:02.683250');
INSERT INTO `django_migrations` VALUES (64, 'submissions', '0029_create_missing_vocal_table', '2025-11-06 17:56:02.686145');
INSERT INTO `django_migrations` VALUES (65, 'submissions', '0030_complete_fix', '2025-11-06 17:56:02.690762');
INSERT INTO `django_migrations` VALUES (66, 'submissions', '0031_auto_20251107_0137', '2025-11-06 17:56:02.694390');
INSERT INTO `django_migrations` VALUES (67, 'submissions', '0032_auto_20251107_0154', '2025-11-06 17:56:02.697537');
INSERT INTO `django_migrations` VALUES (68, 'users', '0004_auto_20251107_0217', '2025-11-06 18:18:07.959125');
INSERT INTO `django_migrations` VALUES (69, 'authtoken', '0004_alter_tokenproxy_options', '2025-11-08 12:51:57.419122');

-- ----------------------------
-- Table structure for django_session
-- ----------------------------
DROP TABLE IF EXISTS `django_session`;
CREATE TABLE `django_session`  (
  `session_key` varchar(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `session_data` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`) USING BTREE,
  INDEX `django_session_expire_date_a5c62663`(`expire_date` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of django_session
-- ----------------------------
INSERT INTO `django_session` VALUES ('0lydvfi90wufb00u7nw5cz5j1dw0pk2c', '.eJxVi0EKwjAQAP-yZynJbrPB3vQjJdnsElFbMM2p-HcpeNDjzDA7zKlvde5NX_OtwAQeTr8uJ7nrcoQD2_Bciz7acBFZ-7Jdv_VvqalVmEAoeJfUURBB1RE1khXzIXPMTM5YA2L0nMQwjR4tFPHnSMZsjgneH6UrMqY:1vHdl2:NrmEOVFzQ7_6lWraaKN5uJs86O4qe7qWh0WobOcfv7Q', '2025-11-22 07:53:12.601713');
INSERT INTO `django_session` VALUES ('0xhtux528vw6jj6z28amatzhqlvhajqh', '.eJxVizkOwjAUBe_iGkXe49CRi1h_s4yARMJxhbg7iUQB5ZuZ91IZ-lZzb_LMV1Zn5dTplyHQTZZDHLMNj5Xl3oYL0dqXbf7av0uFVve-iJ30mCgIUEhEJcUQIgNow8ZZSwadiPWT46IZPIyIGMMOjPUak3p_ALdnMwU:1vHHwM:Si_TyuX_w51AKmaHYSQFwD4D7SOq9oQIbCyNQzw7U30', '2025-11-21 08:35:26.700394');
INSERT INTO `django_session` VALUES ('3ssv0xnjuxdfo7v2cw82hzmm5814z0wt', '.eJxVi0EKwjAQAP-yZylpliS7velHSnazElFbMM2p-HcpeNDjzDA7zLlvde7NXvOtwAQIp18nWe-2HOHANjzXYo82nFXXvmyXb_1bam4VJhCS4tGEEYVG75jJcuaIThhTYCVEYydEWuJVRzMMVkJkS4mcN3h_AJz4Mqs:1vI1rp:bzmFbeaUfXfzmrlok-MOYADWdj5H32aEPwcBe3tzi7k', '2025-11-23 09:37:49.682679');
INSERT INTO `django_session` VALUES ('7jovf1ge99k5wqkt18fwv03dh785bq8g', '.eJxVy80KwjAQBOB32bOUzT_rTV8kpNkNEbUF05yK724LPdTjzDezQkx9qbE3-cQHwxUUXM7dmPJTph322Ib3zPJqwy3nuU_L_dC_S02tbntNLEhakAt6lMLkDVqxDtkoFlOKHjE41MlnZGYi4yiHtIkOVhX4_gCi_zLh:1vH514:5EvN5oe4L9uY9HuKuwJ-zB_UsJWgSs6x0YCtFh6v3zQ', '2025-11-20 18:47:26.405813');
INSERT INTO `django_session` VALUES ('9476fz1dta5n8z29hdn7od7eb0iithzf', '.eJxVi0EKwjAQAP-yZylpliS7velHSnazElFbMM2p-HcpeNDjzDA7zLlvde7NXvOtwAQIp18nWe-2HOHANjzXYo82nFXXvmyXb_1bam4VJhCS4tGEEYVG75jJcuaIThhTYCVEYydEWuJVRzMMVkJkS4mcN3h_AJz4Mqs:1vHlZv:31g5rhnmtj4nvwdPgsk82I3hDWGY6aEnAE0eq44N6j0', '2025-11-22 16:14:15.490547');
INSERT INTO `django_session` VALUES ('9w2zh8s7gc81tk5kfvzjamuotcgkuthj', '.eJxVi0EKwjAQAP-yZylpliS7velHSnazElFbMM2p-HcpeNDjzDA7zLlvde7NXvOtwAQIp18nWe-2HOHANjzXYo82nFXXvmyXb_1bam4VJhCS4tGEEYVG75jJcuaIThhTYCVEYydEWuJVRzMMVkJkS4mcN3h_AJz4Mqs:1vHNNm:k-ZuH4B1fGCHxTD_yXvD-Wnl_NyDidU8tY65slnKWRY', '2025-11-21 14:24:06.916783');
INSERT INTO `django_session` VALUES ('e3cjxm968pymdamuprt40n9xx1oaykyj', '.eJxVi0EKwjAQAP-yZylpliS7velHSnazElFbMM2p-HcpeNDjzDA7zLlvde7NXvOtwAQIp18nWe-2HOHANjzXYo82nFXXvmyXb_1bam4VJhCS4tGEEYVG75jJcuaIThhTYCVEYydEWuJVRzMMVkJkS4mcN3h_AJz4Mqs:1vIPs9:A60Bab1Ape85IKbX617LyNNeQV6EUbM4uCY0KYDHrBo', '2025-11-24 11:15:45.436735');
INSERT INTO `django_session` VALUES ('gi8vgb48zkv6rb5f1r8ds9liiim1vo5a', '.eJxVi0EKwjAQAP-yZylpliS7velHSnazElFbMM2p-HcpeNDjzDA7zLlvde7NXvOtwAQIp18nWe-2HOHANjzXYo82nFXXvmyXb_1bam4VJhCS4tGEEYVG75jJcuaIThhTYCVEYydEWuJVRzMMVkJkS4mcN3h_AJz4Mqs:1vHhXO:L07tZIONgm3dxu__tC3hLmQH-L-7zbL4-p86OHMjq0E', '2025-11-22 11:55:22.239489');
INSERT INTO `django_session` VALUES ('gjvc5i7acutrb9n23q8swguwkeureb52', '.eJxVi0EKwjAQAP-yZylpliS7velHSnazElFbMM2p-HcpeNDjzDA7zLlvde7NXvOtwAQIp18nWe-2HOHANjzXYo82nFXXvmyXb_1bam4VJhCS4tGEEYVG75jJcuaIThhTYCVEYydEWuJVRzMMVkJkS4mcN3h_AJz4Mqs:1vI4J0:dB5-aPVEIB-p7doDCSoJ8LNnurqpQ0q-Ptg684tvbkU', '2025-11-23 12:14:02.809069');
INSERT INTO `django_session` VALUES ('h54v0r6hez4uf8qojpjkmjqxk1giva9n', '.eJxVizkOwjAUBe_iGkXe49CRi1h_s4yARMJxhbg7iUQB5ZuZ91IZ-lZzb_LMV1Zn5dTplyHQTZZDHLMNj5Xl3oYL0dqXbf7av0uFVve-iJ30mCgIUEhEJcUQIgNow8ZZSwadiPWT46IZPIyIGMMOjPUak3p_ALdnMwU:1vHHzz:Ol6LeJfOlf5kGJAvDfxaPL3Oh-kLLgqJsM0stvCz0FQ', '2025-11-21 08:39:11.334558');
INSERT INTO `django_session` VALUES ('ilpv42nj30nbxeg5mecw6c7z4nv7gvpf', '.eJxVizkOwjAUBe_iGkXe49CRi1h_s4yARMJxhbg7iUQB5ZuZ91IZ-lZzb_LMV1Zn5dTplyHQTZZDHLMNj5Xl3oYL0dqXbf7av0uFVve-iJ30mCgIUEhEJcUQIgNow8ZZSwadiPWT46IZPIyIGMMOjPUak3p_ALdnMwU:1vHDx9:I4U5B0-pGRHucEgBsxn7kAyZmNGtdVYOOpa5HFshTRk', '2025-11-21 04:19:59.871132');
INSERT INTO `django_session` VALUES ('ngvtrv3j55a0pfccoqft79n071pk2o9j', '.eJxVizkOwjAUBe_iGkXe49CRi1h_s4yARMJxhbg7iUQB5ZuZ91IZ-lZzb_LMV1Zn5dTplyHQTZZDHLMNj5Xl3oYL0dqXbf7av0uFVve-iJ30mCgIUEhEJcUQIgNow8ZZSwadiPWT46IZPIyIGMMOjPUak3p_ALdnMwU:1vHDkh:bMn6YlT9uMGgVrKTXCZppJ-O4A1ZTUH9DU7rzJeaSGA', '2025-11-21 04:07:07.642766');
INSERT INTO `django_session` VALUES ('nnvsato3ifebxab402q2c4gux4j2bgl5', '.eJxVizkOwjAUBe_iGkXe49CRi1h_s4yARMJxhbg7iUQB5ZuZ91IZ-lZzb_LMV1Zn5dTplyHQTZZDHLMNj5Xl3oYL0dqXbf7av0uFVve-iJ30mCgIUEhEJcUQIgNow8ZZSwadiPWT46IZPIyIGMMOjPUak3p_ALdnMwU:1vHDqN:nUxsxPccxtzb_1sbDBZVPh7fTU-XH-c89NrItpOwB_Q', '2025-11-21 04:12:59.960292');
INSERT INTO `django_session` VALUES ('olcf1svh53nkw0s4p0pic37uxu2kjf89', 'e30:1vH4zX:tVpDrTVj3fJ0rS0GszsJXl6h9sDPH4P2K1tm1mIViwI', '2025-11-20 18:45:51.660655');
INSERT INTO `django_session` VALUES ('orsefvyn6k4c9j8tb2icixvtvikpm30u', '.eJxVi0EKwjAQAP-yZylpliS7velHSnazElFbMM2p-HcpeNDjzDA7zLlvde7NXvOtwAQIp18nWe-2HOHANjzXYo82nFXXvmyXb_1bam4VJhCS4tGEEYVG75jJcuaIThhTYCVEYydEWuJVRzMMVkJkS4mcN3h_AJz4Mqs:1vI67f:Td2qFHM_OmKaBGKDPBiTk51Tz4RPkKcfOvd4ii6f14w', '2025-11-23 14:10:27.667420');
INSERT INTO `django_session` VALUES ('ppedtqyhn7brc1yhzr8lemv1wr5n29uv', '.eJxVizkOwjAUBe_iGkXe49CRi1h_s4yARMJxhbg7iUQB5ZuZ91IZ-lZzb_LMV1Zn5dTplyHQTZZDHLMNj5Xl3oYL0dqXbf7av0uFVve-iJ30mCgIUEhEJcUQIgNow8ZZSwadiPWT46IZPIyIGMMOjPUak3p_ALdnMwU:1vHDxz:YV5CzoSkWa4V7OpgbZOUH6_RmTdQQy9LFJUiv9RgNe0', '2025-11-21 04:20:51.261062');
INSERT INTO `django_session` VALUES ('wqkzcjl51g7f1x0eniknusu61u2gwvf6', '.eJxVizkOwjAUBe_iGkXe49CRi1h_s4yARMJxhbg7iUQB5ZuZ91IZ-lZzb_LMV1Zn5dTplyHQTZZDHLMNj5Xl3oYL0dqXbf7av0uFVve-iJ30mCgIUEhEJcUQIgNow8ZZSwadiPWT46IZPIyIGMMOjPUak3p_ALdnMwU:1vHFZU:mHt6OsGd9hwvhBU2hxF_vAn2gHtpX_bq68dCi2NLS1o', '2025-11-21 06:03:40.918998');
INSERT INTO `django_session` VALUES ('z4ejkhsugrrx67wil0zb4lgq7oeyx4ej', '.eJxVizkOwjAUBe_iGkXe49CRi1h_s4yARMJxhbg7iUQB5ZuZ91IZ-lZzb_LMV1Zn5dTplyHQTZZDHLMNj5Xl3oYL0dqXbf7av0uFVve-iJ30mCgIUEhEJcUQIgNow8ZZSwadiPWT46IZPIyIGMMOjPUak3p_ALdnMwU:1vHDk1:Ztq0ox2jaXpD0GQY1gbxZ_oGP7Z4bWeytGtZS79UBF8', '2025-11-21 04:06:25.815825');
INSERT INTO `django_session` VALUES ('zsbrqagshgqw8welgkwq19na0mjgywos', '.eJxVi0EKwjAQAP-yZylpliS7velHSnazElFbMM2p-HcpeNDjzDA7zLlvde7NXvOtwAQIp18nWe-2HOHANjzXYo82nFXXvmyXb_1bam4VJhCS4tGEEYVG75jJcuaIThhTYCVEYydEWuJVRzMMVkJkS4mcN3h_AJz4Mqs:1vHjeE:_Sgl2wDQaeZCJNiT_hM6ne4AF7nlQsHu306Ksklv3sk', '2025-11-22 14:10:34.638652');

-- ----------------------------
-- Table structure for drama_performance_types
-- ----------------------------
DROP TABLE IF EXISTS `drama_performance_types`;
CREATE TABLE `drama_performance_types`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '戏曲表演形式配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of drama_performance_types
-- ----------------------------
INSERT INTO `drama_performance_types` VALUES (1, 'peking opera', '京剧', 1);
INSERT INTO `drama_performance_types` VALUES (2, 'shaoxing opera', '越剧', 1);

-- ----------------------------
-- Table structure for film_work_types
-- ----------------------------
DROP TABLE IF EXISTS `film_work_types`;
CREATE TABLE `film_work_types`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '影视作品形式配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of film_work_types
-- ----------------------------
INSERT INTO `film_work_types` VALUES (1, 'movie', '电影', 1);
INSERT INTO `film_work_types` VALUES (2, 'teleplay', '电视剧', 1);

-- ----------------------------
-- Table structure for group_categories
-- ----------------------------
DROP TABLE IF EXISTS `group_categories`;
CREATE TABLE `group_categories`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `order` int NOT NULL,
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of group_categories
-- ----------------------------
INSERT INTO `group_categories` VALUES (1, 'GROUP001', '甲组', 1, 1, '2025-11-07 05:49:40', '2025-11-07 06:06:50');
INSERT INTO `group_categories` VALUES (2, 'GROUP002', '乙组', 1, 2, '2025-11-07 05:50:15', '2025-11-07 06:07:32');

-- ----------------------------
-- Table structure for instrumental_performance_types
-- ----------------------------
DROP TABLE IF EXISTS `instrumental_performance_types`;
CREATE TABLE `instrumental_performance_types`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '器乐表演形式配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of instrumental_performance_types
-- ----------------------------
INSERT INTO `instrumental_performance_types` VALUES (1, 'solo', '独奏', 1);
INSERT INTO `instrumental_performance_types` VALUES (2, 'tutti', '合奏', 1);
INSERT INTO `instrumental_performance_types` VALUES (3, 'concerto', '协奏', 1);

-- ----------------------------
-- Table structure for log_records
-- ----------------------------
DROP TABLE IF EXISTS `log_records`;
CREATE TABLE `log_records`  (
  `id` int NOT NULL COMMENT '主键',
  `operation_time` datetime(6) NULL DEFAULT NULL COMMENT '操作发生时间',
  `operation` varchar(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '操作类型（如：用户登录、创建订单）',
  `target_object` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '被操作对象标识',
  `operator_id` int NULL DEFAULT NULL COMMENT '操作执行者ID',
  `ip_address` char(39) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `log_records_operati_89e36b_idx`(`operation` ASC) USING BTREE,
  INDEX `log_records_operati_614b0e_idx`(`operation_time` ASC) USING BTREE,
  INDEX `log_records_operato_0a43f5_idx`(`operator_id` ASC, `operation_time` ASC) USING BTREE,
  INDEX `log_records_target__8c1ce1_idx`(`target_object` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '操作日志（审计/安全追踪）' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of log_records
-- ----------------------------

-- ----------------------------
-- Table structure for page_notices
-- ----------------------------
DROP TABLE IF EXISTS `page_notices`;
CREATE TABLE `page_notices`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `page` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `notice_title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `notice_content` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `page`(`page` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '提示词表\r\n' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of page_notices
-- ----------------------------

-- ----------------------------
-- Table structure for participants_author_craft
-- ----------------------------
DROP TABLE IF EXISTS `participants_author_craft`;
CREATE TABLE `participants_author_craft`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作者姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_author_craft_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_author_craft_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_craft` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '手工艺制作作者' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_author_craft
-- ----------------------------

-- ----------------------------
-- Table structure for participants_author_film
-- ----------------------------
DROP TABLE IF EXISTS `participants_author_film`;
CREATE TABLE `participants_author_film`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作者姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_author_film_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_author_film_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_film` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '影视作品作者' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_author_film
-- ----------------------------

-- ----------------------------
-- Table structure for participants_calligraphy
-- ----------------------------
DROP TABLE IF EXISTS `participants_calligraphy`;
CREATE TABLE `participants_calligraphy`  (
  `id` bigint NOT NULL COMMENT 'ID',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作者姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_calligraphy_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_calligraphy_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_calligraphy` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '书法参赛人员' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_calligraphy
-- ----------------------------

-- ----------------------------
-- Table structure for participants_painting
-- ----------------------------
DROP TABLE IF EXISTS `participants_painting`;
CREATE TABLE `participants_painting`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作者姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_painting_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_painting_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_painting` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '绘画参赛人员' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_painting
-- ----------------------------

-- ----------------------------
-- Table structure for participants_student
-- ----------------------------
DROP TABLE IF EXISTS `participants_student`;
CREATE TABLE `participants_student`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `grade` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '年级',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `batch` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '批次',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_student_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_student_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_workshop` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '艺术实践工作坊学生' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_student
-- ----------------------------

-- ----------------------------
-- Table structure for participants_student_dance
-- ----------------------------
DROP TABLE IF EXISTS `participants_student_dance`;
CREATE TABLE `participants_student_dance`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `grade` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '年级',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_student_dance_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_student_dance_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_dance` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '参展学生（舞蹈）' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_student_dance
-- ----------------------------

-- ----------------------------
-- Table structure for participants_student_drama
-- ----------------------------
DROP TABLE IF EXISTS `participants_student_drama`;
CREATE TABLE `participants_student_drama`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '角色',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `grade` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '年级',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_student_drama_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_student_drama_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_drama` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '参展学生/学生伴奏（戏曲）' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_student_drama
-- ----------------------------

-- ----------------------------
-- Table structure for participants_student_instrumental
-- ----------------------------
DROP TABLE IF EXISTS `participants_student_instrumental`;
CREATE TABLE `participants_student_instrumental`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `grade` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '年级',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_student_instr_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_student_instr_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_instrumental` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '参展学生' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_student_instrumental
-- ----------------------------

-- ----------------------------
-- Table structure for participants_student_recitation
-- ----------------------------
DROP TABLE IF EXISTS `participants_student_recitation`;
CREATE TABLE `participants_student_recitation`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '角色',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `grade` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '年级',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_student_recitation_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_student_recitation_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_recitation` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '参展学生/学生伴奏（朗诵）' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_student_recitation
-- ----------------------------

-- ----------------------------
-- Table structure for participants_teacher
-- ----------------------------
DROP TABLE IF EXISTS `participants_teacher`;
CREATE TABLE `participants_teacher`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `batch` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '批次',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_teacher_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_teacher_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_workshop` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '艺术实践工作坊带队教师' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_teacher
-- ----------------------------

-- ----------------------------
-- Table structure for participants_teacher_dance
-- ----------------------------
DROP TABLE IF EXISTS `participants_teacher_dance`;
CREATE TABLE `participants_teacher_dance`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_teacher_dance_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_teacher_dance_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_dance` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '指导教师（舞蹈）' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_teacher_dance
-- ----------------------------

-- ----------------------------
-- Table structure for participants_teacher_drama
-- ----------------------------
DROP TABLE IF EXISTS `participants_teacher_drama`;
CREATE TABLE `participants_teacher_drama`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '角色',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_teacher_drama_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_teacher_drama_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_drama` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '指导教师/老师伴奏（戏曲）' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_teacher_drama
-- ----------------------------

-- ----------------------------
-- Table structure for participants_teacher_instrumental
-- ----------------------------
DROP TABLE IF EXISTS `participants_teacher_instrumental`;
CREATE TABLE `participants_teacher_instrumental`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_teacher_instr_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_teacher_instr_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_instrumental` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '指导教师' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_teacher_instrumental
-- ----------------------------

-- ----------------------------
-- Table structure for participants_teacher_recitation
-- ----------------------------
DROP TABLE IF EXISTS `participants_teacher_recitation`;
CREATE TABLE `participants_teacher_recitation`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '角色',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `school` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_teacher_recitation_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_teacher_recitation_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_recitation` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '指导教师/老师伴奏（朗诵）' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_teacher_recitation
-- ----------------------------

-- ----------------------------
-- Table structure for participants_vocal
-- ----------------------------
DROP TABLE IF EXISTS `participants_vocal`;
CREATE TABLE `participants_vocal`  (
  `id` bigint NOT NULL COMMENT 'ID',
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '角色',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '姓名',
  `id_card` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '身份证号',
  `ethnicity` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '民族',
  `age` int NULL DEFAULT NULL COMMENT '年龄',
  `gender` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '性别',
  `grade` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '年级',
  `student_id` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学籍号',
  `contact` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系方式',
  `submission_id` bigint NULL DEFAULT NULL COMMENT '申报',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_participants_vocal_submission`(`submission_id` ASC) USING BTREE,
  CONSTRAINT `fk_participants_vocal_submission` FOREIGN KEY (`submission_id`) REFERENCES `submissions_vocal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '声乐参赛人员' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of participants_vocal
-- ----------------------------

-- ----------------------------
-- Table structure for recitation_performance_types
-- ----------------------------
DROP TABLE IF EXISTS `recitation_performance_types`;
CREATE TABLE `recitation_performance_types`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '朗诵表演形式配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of recitation_performance_types
-- ----------------------------
INSERT INTO `recitation_performance_types` VALUES (1, 'poetry', '诗歌', 1);
INSERT INTO `recitation_performance_types` VALUES (2, 'prose', '散文', 1);

-- ----------------------------
-- Table structure for submissions_achievement
-- ----------------------------
DROP TABLE IF EXISTS `submissions_achievement`;
CREATE TABLE `submissions_achievement`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '优秀成果名称',
  `authors` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作者姓名',
  `responsible_position` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '负责人职称',
  `email` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '电子邮箱',
  `achievement_code` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '优秀成果代码',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '优秀成果简介',
  `submit_unit` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '报送单位',
  `responsible_unit` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '负责人单位',
  `responsible_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '负责人电话',
  `material_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '材料上传',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `category_id` bigint NULL DEFAULT NULL COMMENT '类别（根据大标题的选题方向）',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  `parent_category_id` bigint NULL DEFAULT NULL COMMENT '父类别（大标题）',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_achievem_parent_category_id_8a5f3569_fk_achieveme`(`parent_category_id` ASC) USING BTREE,
  INDEX `submissions_achievem_category_id_9c61da9e_fk_achieveme`(`category_id` ASC) USING BTREE,
  CONSTRAINT `submissions_achievem_category_id_9c61da9e_fk_achieveme` FOREIGN KEY (`category_id`) REFERENCES `achievement_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `submissions_achievem_parent_category_id_8a5f3569_fk_achieveme` FOREIGN KEY (`parent_category_id`) REFERENCES `achievement_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '中小学美育改革创新优秀成果' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_achievement
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_calligraphy
-- ----------------------------
DROP TABLE IF EXISTS `submissions_calligraphy`;
CREATE TABLE `submissions_calligraphy`  (
  `id` bigint NOT NULL COMMENT 'ID',
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品名称',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `width_cm` int NULL DEFAULT NULL COMMENT '作品宽度(cm)',
  `height_cm` int NULL DEFAULT NULL COMMENT '作品高度(cm)',
  `creation_time` date NULL DEFAULT NULL COMMENT '创作时间',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '创作说明（包括作品主题和创作过程）',
  `artwork_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传作品',
  `instructor_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '指导教师',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `calligraphy_type_id` bigint NULL DEFAULT NULL COMMENT '作品形式',
  `group_id` bigint NULL DEFAULT NULL COMMENT '组别',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_calligra_calligraphy_type_id_7f6578c9_fk_calligrap`(`calligraphy_type_id` ASC) USING BTREE,
  INDEX `submissions_calligraphy_group_id_46614d28_fk_group_categories_id`(`group_id` ASC) USING BTREE,
  CONSTRAINT `submissions_calligra_calligraphy_type_id_7f6578c9_fk_calligrap` FOREIGN KEY (`calligraphy_type_id`) REFERENCES `calligraphy_types` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `submissions_calligraphy_group_id_46614d28_fk_group_categories_id` FOREIGN KEY (`group_id`) REFERENCES `group_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '书法作品报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_calligraphy
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_craft
-- ----------------------------
DROP TABLE IF EXISTS `submissions_craft`;
CREATE TABLE `submissions_craft`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品名称',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `artwork_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传作品',
  `creation_time` date NULL DEFAULT NULL COMMENT '创作时间',
  `width_cm` int NULL DEFAULT NULL COMMENT '作品宽度(cm)',
  `height_cm` int NULL DEFAULT NULL COMMENT '作品长度(cm)',
  `instructor_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '指导教师',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '创作说明（包括作品主题和创作过程）',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `group_id` bigint NULL DEFAULT NULL COMMENT '组别',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  `work_category_id` bigint NULL DEFAULT NULL COMMENT '作品类型',
  `work_type_id` bigint NULL DEFAULT NULL COMMENT '作品形式',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_craft_group_id_dd2dbeff_fk_group_categories_id`(`group_id` ASC) USING BTREE,
  INDEX `submissions_craft_work_type_id_foreign`(`work_type_id` ASC) USING BTREE,
  INDEX `submissions_craft_work_category_id_foreign`(`work_category_id` ASC) USING BTREE,
  CONSTRAINT `submissions_craft_group_id_dd2dbeff_fk_group_categories_id` FOREIGN KEY (`group_id`) REFERENCES `group_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `submissions_craft_work_category_id_foreign` FOREIGN KEY (`work_category_id`) REFERENCES `craft_work_categories` (`id`) ON DELETE SET NULL ON UPDATE RESTRICT,
  CONSTRAINT `submissions_craft_work_type_id_foreign` FOREIGN KEY (`work_type_id`) REFERENCES `craft_work_types` (`id`) ON DELETE SET NULL ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '手工艺制作报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_craft
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_dance
-- ----------------------------
DROP TABLE IF EXISTS `submissions_dance`;
CREATE TABLE `submissions_dance`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品名称',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `duration_minutes` int NULL DEFAULT NULL COMMENT '作品时长（分）',
  `duration_seconds` int NULL DEFAULT NULL COMMENT '作品时长（秒）',
  `performer_count` int NULL DEFAULT NULL COMMENT '表演人数',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `is_original` tinyint(1) NULL DEFAULT NULL COMMENT '是否为本届展演原创',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '作品描述',
  `video_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传作品',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `group_id` bigint NULL DEFAULT NULL COMMENT '组别',
  `performance_form_id` bigint NULL DEFAULT NULL COMMENT '表演形式',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_dance_group_id_d3d521bc_fk_group_categories_id`(`group_id` ASC) USING BTREE,
  INDEX `submissions_dance_performance_form_id_c46a2649_fk_dance_per`(`performance_form_id` ASC) USING BTREE,
  CONSTRAINT `submissions_dance_group_id_d3d521bc_fk_group_categories_id` FOREIGN KEY (`group_id`) REFERENCES `group_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `submissions_dance_performance_form_id_c46a2649_fk_dance_per` FOREIGN KEY (`performance_form_id`) REFERENCES `dance_performance_types` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '舞蹈作品报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_dance
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_drama
-- ----------------------------
DROP TABLE IF EXISTS `submissions_drama`;
CREATE TABLE `submissions_drama`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品名称',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `duration_minutes` int NULL DEFAULT NULL COMMENT '作品时长（分）',
  `duration_seconds` int NULL DEFAULT NULL COMMENT '作品时长（秒）',
  `performer_count` int NULL DEFAULT NULL COMMENT '表演人数',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `is_original` tinyint(1) NULL DEFAULT NULL COMMENT '是否为本届展演原创',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '作品描述',
  `video_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传作品',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `group_id` bigint NULL DEFAULT NULL COMMENT '组别',
  `performance_form_id` bigint NULL DEFAULT NULL COMMENT '表演形式',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_drama_group_id_c14165c6_fk_group_categories_id`(`group_id` ASC) USING BTREE,
  INDEX `submissions_drama_performance_form_id_ce48b6d0_fk_drama_per`(`performance_form_id` ASC) USING BTREE,
  CONSTRAINT `submissions_drama_group_id_c14165c6_fk_group_categories_id` FOREIGN KEY (`group_id`) REFERENCES `group_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `submissions_drama_performance_form_id_ce48b6d0_fk_drama_per` FOREIGN KEY (`performance_form_id`) REFERENCES `drama_performance_types` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '戏曲作品报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_drama
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_film
-- ----------------------------
DROP TABLE IF EXISTS `submissions_film`;
CREATE TABLE `submissions_film`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品名称',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `video_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传作品',
  `creation_time` date NULL DEFAULT NULL COMMENT '创作时间',
  `instructor_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '指导老师',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '创作说明（包括作品主题和创作过程）',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `group_id` bigint NULL DEFAULT NULL COMMENT '组别',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  `work_type_id` bigint NULL DEFAULT NULL COMMENT '作品形式',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_film_group_id_5115dc23_fk_group_categories_id`(`group_id` ASC) USING BTREE,
  INDEX `submissions_film_work_type_id_foreign`(`work_type_id` ASC) USING BTREE,
  CONSTRAINT `submissions_film_group_id_5115dc23_fk_group_categories_id` FOREIGN KEY (`group_id`) REFERENCES `group_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `submissions_film_work_type_id_foreign` FOREIGN KEY (`work_type_id`) REFERENCES `film_work_types` (`id`) ON DELETE SET NULL ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '影视作品报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_film
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_instrumental
-- ----------------------------
DROP TABLE IF EXISTS `submissions_instrumental`;
CREATE TABLE `submissions_instrumental`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品名称',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `duration_minutes` int NULL DEFAULT NULL COMMENT '作品时长（分）',
  `duration_seconds` int NULL DEFAULT NULL COMMENT '作品时长（秒）',
  `performer_count` int NULL DEFAULT NULL COMMENT '表演人数',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `is_original` tinyint(1) NULL DEFAULT NULL COMMENT '是否为本届展演原创',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '作品描述',
  `video_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传作品',
  `conductor_type` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `group_id` bigint NULL DEFAULT NULL COMMENT '组别',
  `performance_form_id` bigint NULL DEFAULT NULL COMMENT '表演形式',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_instrume_group_id_a943ff88_fk_group_cat`(`group_id` ASC) USING BTREE,
  INDEX `submissions_instrume_performance_form_id_42a6a58e_fk_instrumen`(`performance_form_id` ASC) USING BTREE,
  CONSTRAINT `submissions_instrume_group_id_a943ff88_fk_group_cat` FOREIGN KEY (`group_id`) REFERENCES `group_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `submissions_instrume_performance_form_id_42a6a58e_fk_instrumen` FOREIGN KEY (`performance_form_id`) REFERENCES `instrumental_performance_types` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '器乐作品报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_instrumental
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_painting
-- ----------------------------
DROP TABLE IF EXISTS `submissions_painting`;
CREATE TABLE `submissions_painting`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品名称',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `width_cm` int NULL DEFAULT NULL COMMENT '作品宽度(cm)',
  `height_cm` int NULL DEFAULT NULL COMMENT '作品长度(cm)',
  `creation_time` date NULL DEFAULT NULL COMMENT '创作时间',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '创作说明（包括作品主题和创作过程）',
  `artwork_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传作品',
  `instructor_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '指导教师',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `artwork_type_id` bigint NULL DEFAULT NULL COMMENT '作品形式',
  `group_id` bigint NULL DEFAULT NULL COMMENT '组别',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_painting_artwork_type_id_89b94be4_fk_artwork_t`(`artwork_type_id` ASC) USING BTREE,
  INDEX `submissions_painting_group_id_99f17308_fk_group_categories_id`(`group_id` ASC) USING BTREE,
  CONSTRAINT `submissions_painting_artwork_type_id_89b94be4_fk_artwork_t` FOREIGN KEY (`artwork_type_id`) REFERENCES `artwork_types` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `submissions_painting_group_id_99f17308_fk_group_categories_id` FOREIGN KEY (`group_id`) REFERENCES `group_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '绘画作品报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_painting
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_recitation
-- ----------------------------
DROP TABLE IF EXISTS `submissions_recitation`;
CREATE TABLE `submissions_recitation`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品名称',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `duration_minutes` int NULL DEFAULT NULL COMMENT '作品时长（分）',
  `duration_seconds` int NULL DEFAULT NULL COMMENT '作品时长（秒）',
  `performer_count` int NULL DEFAULT NULL COMMENT '表演人数',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `is_original` tinyint(1) NULL DEFAULT NULL COMMENT '是否为本届展演原创',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '作品描述',
  `video_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传作品',
  `recitation_text_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传朗诵文稿',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `group_id` bigint NULL DEFAULT NULL COMMENT '组别',
  `performance_form_id` bigint NULL DEFAULT NULL COMMENT '表演形式',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_recitation_group_id_d1e649e8_fk_group_categories_id`(`group_id` ASC) USING BTREE,
  INDEX `submissions_recitati_performance_form_id_dbb1e9e5_fk_recitatio`(`performance_form_id` ASC) USING BTREE,
  CONSTRAINT `submissions_recitati_performance_form_id_dbb1e9e5_fk_recitatio` FOREIGN KEY (`performance_form_id`) REFERENCES `recitation_performance_types` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `submissions_recitation_group_id_d1e649e8_fk_group_categories_id` FOREIGN KEY (`group_id`) REFERENCES `group_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '朗诵作品报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_recitation
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_vocal
-- ----------------------------
DROP TABLE IF EXISTS `submissions_vocal`;
CREATE TABLE `submissions_vocal`  (
  `id` bigint NOT NULL COMMENT 'ID',
  `performance_form_old` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `group_old` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品标题',
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '作品描述',
  `duration_minutes` int NULL DEFAULT NULL COMMENT '作品时长（分）',
  `duration_seconds` int NULL DEFAULT NULL COMMENT '作品时长（秒）',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `performer_count` int NULL DEFAULT NULL COMMENT '表演人数',
  `video_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '作品视频',
  `score_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '合唱谱',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  `performance_form_id` bigint NULL DEFAULT NULL,
  `group_id` bigint NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_vocal_user`(`user_id` ASC) USING BTREE,
  INDEX `fk_vocal_performance_form`(`performance_form_id` ASC) USING BTREE,
  INDEX `fk_vocal_group`(`group_id` ASC) USING BTREE,
  CONSTRAINT `fk_vocal_group` FOREIGN KEY (`group_id`) REFERENCES `group_categories` (`id`) ON DELETE SET NULL ON UPDATE RESTRICT,
  CONSTRAINT `fk_vocal_performance_form` FOREIGN KEY (`performance_form_id`) REFERENCES `vocal_performance_forms` (`id`) ON DELETE SET NULL ON UPDATE RESTRICT,
  CONSTRAINT `fk_vocal_user` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '声乐作品报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_vocal
-- ----------------------------

-- ----------------------------
-- Table structure for submissions_workshop
-- ----------------------------
DROP TABLE IF EXISTS `submissions_workshop`;
CREATE TABLE `submissions_workshop`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `project_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '项目名称',
  `contact_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话',
  `contact_position` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人职务',
  `contact_address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '联系地址',
  `contact_unit` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人单位',
  `email` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '电子邮箱',
  `project_intro` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '工作坊项目简介',
  `design_idea` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '设计思路和特色描述',
  `exhibition_plan` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '展区设计方案',
  `video_file` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '上传工作坊视频',
  `has_design_image` tinyint(1) NULL DEFAULT NULL COMMENT '本方案是否附设计图',
  `design_image_sent` tinyint(1) NULL DEFAULT NULL COMMENT '设计图已发送',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '状态',
  `rejection_reason` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL COMMENT '驳回理由',
  `has_read_terms` tinyint(1) NULL DEFAULT NULL COMMENT '已阅读须知',
  `created_at` datetime(6) NULL DEFAULT NULL COMMENT '创建时间',
  `updated_at` datetime(6) NULL DEFAULT NULL COMMENT '更新时间',
  `category_id` bigint NULL DEFAULT NULL COMMENT '类别',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `submissions_workshop_category_id_e82e1a8b_fk_workshop_`(`category_id` ASC) USING BTREE,
  CONSTRAINT `submissions_workshop_category_id_e82e1a8b_fk_workshop_` FOREIGN KEY (`category_id`) REFERENCES `workshop_categories` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '艺术实践工作坊报名' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of submissions_workshop
-- ----------------------------

-- ----------------------------
-- Table structure for test_log
-- ----------------------------
DROP TABLE IF EXISTS `test_log`;
CREATE TABLE `test_log`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `operation_time` datetime(6) NOT NULL COMMENT '操作时间，不能为空',
  `operation` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '操作类型（如创建用户、更新信息、删除用户等），不能为空',
  `target_object` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '操作目标对象（如用户、作品等，如\"用户ID:1001\"、\"报名ID:2023\"），不能为空',
  `operator_id` bigint NOT NULL COMMENT '操作人员ID（关联到users_user表的id字段），不能为空',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `log_records_operator_id_053708ac_fk_users_user_id`(`operator_id` ASC) USING BTREE,
  CONSTRAINT `log_records_operator_id_053708ac_fk_users_user_id` FOREIGN KEY (`operator_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of test_log
-- ----------------------------

-- ----------------------------
-- Table structure for users_loginattempt
-- ----------------------------
DROP TABLE IF EXISTS `users_loginattempt`;
CREATE TABLE `users_loginattempt`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `login_identifier` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `ip_address` char(39) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `is_successful` tinyint(1) NOT NULL,
  `attempt_time` datetime(6) NOT NULL,
  `user_id` bigint NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `users_login_login_i_6dbe51_idx`(`login_identifier` ASC, `attempt_time` ASC) USING BTREE,
  INDEX `users_login_ip_addr_812c26_idx`(`ip_address` ASC, `attempt_time` ASC) USING BTREE,
  INDEX `users_login_user_id_a79fea_idx`(`user_id` ASC, `attempt_time` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 45 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of users_loginattempt
-- ----------------------------
INSERT INTO `users_loginattempt` VALUES (1, 'admin', '127.0.0.1', 1, '2025-11-06 18:45:51.646355', 1);
INSERT INTO `users_loginattempt` VALUES (2, 'admin', '127.0.0.1', 1, '2025-11-06 18:47:26.389875', 1);
INSERT INTO `users_loginattempt` VALUES (3, 'admin', '127.0.0.1', 1, '2025-11-06 18:50:17.330617', 1);
INSERT INTO `users_loginattempt` VALUES (4, 'admin', '127.0.0.1', 1, '2025-11-06 18:56:59.869060', 1);
INSERT INTO `users_loginattempt` VALUES (5, 'admin', '127.0.0.1', 1, '2025-11-07 01:34:53.179537', 1);
INSERT INTO `users_loginattempt` VALUES (7, 'admin', '127.0.0.1', 1, '2025-11-07 02:11:53.578083', 1);
INSERT INTO `users_loginattempt` VALUES (8, 'admin', '127.0.0.1', 1, '2025-11-07 02:14:52.667630', 1);
INSERT INTO `users_loginattempt` VALUES (9, 'admin2', '127.0.0.1', 1, '2025-11-07 04:06:25.792415', 3);
INSERT INTO `users_loginattempt` VALUES (10, 'admin2', '127.0.0.1', 1, '2025-11-07 04:07:07.628906', 3);
INSERT INTO `users_loginattempt` VALUES (11, 'admin2', '127.0.0.1', 1, '2025-11-07 04:12:59.947289', 3);
INSERT INTO `users_loginattempt` VALUES (12, 'admin2', '127.0.0.1', 1, '2025-11-07 04:13:10.266532', 3);
INSERT INTO `users_loginattempt` VALUES (13, 'admin2', '127.0.0.1', 1, '2025-11-07 04:19:59.857361', 3);
INSERT INTO `users_loginattempt` VALUES (14, 'admin2', '127.0.0.1', 1, '2025-11-07 04:20:51.247871', 3);
INSERT INTO `users_loginattempt` VALUES (15, 'admin2', '127.0.0.1', 1, '2025-11-07 06:00:18.170628', 3);
INSERT INTO `users_loginattempt` VALUES (16, 'admin2', '127.0.0.1', 1, '2025-11-07 06:03:40.905497', 3);
INSERT INTO `users_loginattempt` VALUES (18, 'admin2', '127.0.0.1', 1, '2025-11-07 06:24:19.684249', 3);
INSERT INTO `users_loginattempt` VALUES (19, 'admin', '127.0.0.1', 1, '2025-11-07 07:19:27.207026', 1);
INSERT INTO `users_loginattempt` VALUES (20, 'admin2', '127.0.0.1', 1, '2025-11-07 08:35:26.690625', 3);
INSERT INTO `users_loginattempt` VALUES (23, 'admin2', '127.0.0.1', 1, '2025-11-07 08:39:11.316922', 3);
INSERT INTO `users_loginattempt` VALUES (24, 'admin2', '127.0.0.1', 1, '2025-11-07 14:24:06.884564', 3);
INSERT INTO `users_loginattempt` VALUES (25, 'admin2', '127.0.0.1', 1, '2025-11-08 07:39:29.943512', 3);
INSERT INTO `users_loginattempt` VALUES (26, 'admin', '127.0.0.1', 1, '2025-11-08 07:39:33.113627', 1);
INSERT INTO `users_loginattempt` VALUES (27, 'admin', '127.0.0.1', 1, '2025-11-08 07:53:05.613369', 1);
INSERT INTO `users_loginattempt` VALUES (28, 'admin2', '127.0.0.1', 1, '2025-11-08 07:53:08.887339', 3);
INSERT INTO `users_loginattempt` VALUES (29, 'admin', '127.0.0.1', 1, '2025-11-08 07:53:12.572656', 1);
INSERT INTO `users_loginattempt` VALUES (30, 'admin2', '127.0.0.1', 1, '2025-11-08 11:15:34.709793', 3);
INSERT INTO `users_loginattempt` VALUES (31, 'admin2', '127.0.0.1', 1, '2025-11-08 11:55:22.214361', 3);
INSERT INTO `users_loginattempt` VALUES (32, 'admin2', '127.0.0.1', 1, '2025-11-08 14:10:34.591658', 3);
INSERT INTO `users_loginattempt` VALUES (33, 'admin2', '127.0.0.1', 1, '2025-11-08 16:14:15.316029', 3);
INSERT INTO `users_loginattempt` VALUES (34, 'admin2', '127.0.0.1', 1, '2025-11-09 09:37:49.649736', 3);
INSERT INTO `users_loginattempt` VALUES (35, 'admin2', '127.0.0.1', 1, '2025-11-09 12:14:02.767375', 3);
INSERT INTO `users_loginattempt` VALUES (36, 'admin2', '127.0.0.1', 1, '2025-11-09 14:10:27.637319', 3);
INSERT INTO `users_loginattempt` VALUES (37, 'admin2', '127.0.0.1', 1, '2025-11-10 03:56:18.937300', 3);
INSERT INTO `users_loginattempt` VALUES (38, 'admin2', '127.0.0.1', 1, '2025-11-10 08:43:11.000846', 3);
INSERT INTO `users_loginattempt` VALUES (40, 'admin2', '127.0.0.1', 1, '2025-11-10 11:10:03.656085', 3);
INSERT INTO `users_loginattempt` VALUES (43, 'testuser', '127.0.0.1', 1, '2025-11-10 11:13:50.234333', 4);
INSERT INTO `users_loginattempt` VALUES (44, 'admin2', '127.0.0.1', 1, '2025-11-10 11:15:45.406552', 3);

-- ----------------------------
-- Table structure for users_user
-- ----------------------------
DROP TABLE IF EXISTS `users_user`;
CREATE TABLE `users_user`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键id',
  `last_login` datetime(6) NULL DEFAULT NULL COMMENT '最后登录时间',
  `is_superuser` tinyint(1) NOT NULL COMMENT '是否为超级用户：拥有所有权限',
  `account` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '用户登录账号，唯一标识',
  `password` varchar(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '密码',
  `username` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '学校/地区名称：仅普通用户需填写',
  `is_active` tinyint(1) NOT NULL COMMENT '是否激活：用户账户是否可用',
  `modifier_name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人姓名：学校联系人姓名',
  `modifier_contact` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '联系人电话：学校联系人电话',
  `is_staff` tinyint(1) NOT NULL COMMENT '是否为管理员：控制是否可访问管理后台',
  `date_joined` datetime(6) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `account`(`account` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 5 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of users_user
-- ----------------------------
INSERT INTO `users_user` VALUES (1, '2025-11-08 07:53:12.593834', 1, 'admin', 'pbkdf2_sha256$1000000$0zljyWdi2o3NG4y8eqYGzC$m0z6YAY4/x7qh9tw4wfB9XRWYfPI79TGNfLpdaGJc04=', NULL, 1, '袁鑫', '19855416986', 1, '2025-11-06 18:21:59.352061');
INSERT INTO `users_user` VALUES (3, '2025-11-10 11:15:45.430011', 1, 'admin2', 'pbkdf2_sha256$1000000$mt3MJhWkZRezFjjKVbRGHF$o1r8E84Kk7roprL7craSR3jg3M1Dul3ia4h5UuMRjhQ=', NULL, 1, NULL, NULL, 1, '2025-11-07 03:54:30.375950');
INSERT INTO `users_user` VALUES (4, '2025-11-10 11:13:50.268783', 0, 'testuser', 'pbkdf2_sha256$1000000$iz5iBgaEiWH3XyEMjhpYNm$FaqH+mq7jKBcILa8kOGsq9tO6nMLoEFR/Df/EkJa1e4=', NULL, 1, NULL, NULL, 0, '2025-11-10 11:12:59.638128');

-- ----------------------------
-- Table structure for users_user_groups
-- ----------------------------
DROP TABLE IF EXISTS `users_user_groups`;
CREATE TABLE `users_user_groups`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL COMMENT '用户ID，外键关联users_user表的id字段',
  `group_id` int NOT NULL COMMENT '用户组ID，外键关联auth_group表的id字段',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `users_user_groups_user_id_group_id_b88eab82_uniq`(`user_id` ASC, `group_id` ASC) USING BTREE,
  INDEX `users_user_groups_group_id_9afc8d0e_fk_auth_group_id`(`group_id` ASC) USING BTREE,
  CONSTRAINT `users_user_groups_group_id_9afc8d0e_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `users_user_groups_user_id_5f6f5a90_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '用户-用户组关联表，存储用户与用户组之间的多对多关系' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of users_user_groups
-- ----------------------------
INSERT INTO `users_user_groups` VALUES (1, 3, 3);

-- ----------------------------
-- Table structure for users_user_user_permissions
-- ----------------------------
DROP TABLE IF EXISTS `users_user_user_permissions`;
CREATE TABLE `users_user_user_permissions`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL COMMENT '用户ID，外键关联users_user表的id字段',
  `permission_id` int NOT NULL COMMENT '权限ID，外键关联auth_permission表的id字段',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `users_user_user_permissions_user_id_permission_id_43338c45_uniq`(`user_id` ASC, `permission_id` ASC) USING BTREE,
  INDEX `users_user_user_perm_permission_id_0b93982e_fk_auth_perm`(`permission_id` ASC) USING BTREE,
  CONSTRAINT `users_user_user_perm_permission_id_0b93982e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `users_user_user_permissions_user_id_20aca447_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '用户-权限关联表，存储用户与权限之间的多对多关系' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of users_user_user_permissions
-- ----------------------------

-- ----------------------------
-- Table structure for vocal_performance_forms
-- ----------------------------
DROP TABLE IF EXISTS `vocal_performance_forms`;
CREATE TABLE `vocal_performance_forms`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `is_active` tinyint(1) NULL DEFAULT 1,
  `order` int NULL DEFAULT 0,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 7 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of vocal_performance_forms
-- ----------------------------
INSERT INTO `vocal_performance_forms` VALUES (5, 'solo', '独唱', 1, 0, '2025-11-09 21:04:52.000000', '2025-11-09 21:04:52.000000');
INSERT INTO `vocal_performance_forms` VALUES (6, 'chorus', '合唱', 1, 0, '2025-11-09 21:09:26.000000', '2025-11-09 22:36:00.000000');

-- ----------------------------
-- Table structure for workshop_categories
-- ----------------------------
DROP TABLE IF EXISTS `workshop_categories`;
CREATE TABLE `workshop_categories`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '编码',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '名称',
  `is_active` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 5 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '工作坊类别配置' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of workshop_categories
-- ----------------------------
INSERT INTO `workshop_categories` VALUES (1, '1', '编织', 1);
INSERT INTO `workshop_categories` VALUES (2, '2', '剪纸', 1);
INSERT INTO `workshop_categories` VALUES (3, '3', '皮影', 1);

SET FOREIGN_KEY_CHECKS = 1;
