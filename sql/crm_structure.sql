CREATE DATABASE  IF NOT EXISTS `crm` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `crm`;
-- MySQL dump 10.13  Distrib 8.0.40, for macos14 (arm64)
--
-- Host: aurora-cluster.cluster-cbckat244yaq.ap-southeast-1.rds.amazonaws.com    Database: crm
-- ------------------------------------------------------
-- Server version	8.0.28

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
SET @MYSQLDUMP_TEMP_LOG_BIN = @@SESSION.SQL_LOG_BIN;
SET @@SESSION.SQL_LOG_BIN= 0;

--
-- GTID state at the beginning of the backup 
--

SET @@GLOBAL.GTID_PURGED=/*!80000 '+'*/ '';

--
-- Temporary view structure for view `AccountView`
--

DROP TABLE IF EXISTS `AccountView`;
/*!50001 DROP VIEW IF EXISTS `AccountView`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `AccountView` AS SELECT 
 1 AS `account_uuid`,
 1 AS `client_uuid`,
 1 AS `type`,
 1 AS `status`,
 1 AS `opening_date`,
 1 AS `initial_deposit`,
 1 AS `currency_code`,
 1 AS `branch_id`,
 1 AS `email`,
 1 AS `client_full_name`,
 1 AS `managed_by_user_uuid`,
 1 AS `agent_full_name`,
 1 AS `branch`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `Audit_LogView`
--

DROP TABLE IF EXISTS `Audit_LogView`;
/*!50001 DROP VIEW IF EXISTS `Audit_LogView`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `Audit_LogView` AS SELECT 
 1 AS `log_id`,
 1 AS `action_by_user_uuid`,
 1 AS `action_to_uuid`,
 1 AS `after_value`,
 1 AS `attribute_name`,
 1 AS `before_value`,
 1 AS `crud_action`,
 1 AS `action_table`,
 1 AS `API_path`,
 1 AS `log_type`,
 1 AS `date_time`,
 1 AS `log_message`,
 1 AS `action_by_full_name`,
 1 AS `action_by_user_role`,
 1 AS `managed_by_user_uuid`,
 1 AS `managed_by_full_name`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `ClientView`
--

DROP TABLE IF EXISTS `ClientView`;
/*!50001 DROP VIEW IF EXISTS `ClientView`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `ClientView` AS SELECT 
 1 AS `client_uuid`,
 1 AS `first_name`,
 1 AS `last_name`,
 1 AS `date_of_birth`,
 1 AS `gender`,
 1 AS `email`,
 1 AS `phone`,
 1 AS `address`,
 1 AS `city`,
 1 AS `state`,
 1 AS `country`,
 1 AS `postal_code`,
 1 AS `created_datetime`,
 1 AS `created_by_user_uuid`,
 1 AS `managed_by_user_uuid`,
 1 AS `deleted`,
 1 AS `verified`,
 1 AS `client_full_name`,
 1 AS `created_full_name`,
 1 AS `managed_full_name`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `Root_AdminView`
--

DROP TABLE IF EXISTS `Root_AdminView`;
/*!50001 DROP VIEW IF EXISTS `Root_AdminView`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `Root_AdminView` AS SELECT 
 1 AS `user_uuid`,
 1 AS `session_token`,
 1 AS `password`,
 1 AS `salt`,
 1 AS `full_name`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `UserView`
--

DROP TABLE IF EXISTS `UserView`;
/*!50001 DROP VIEW IF EXISTS `UserView`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `UserView` AS SELECT 
 1 AS `user_uuid`,
 1 AS `first_name`,
 1 AS `last_name`,
 1 AS `email`,
 1 AS `created_datetime`,
 1 AS `created_by_uuid`,
 1 AS `user_role`,
 1 AS `deleted`,
 1 AS `created_full_name`,
 1 AS `user_full_name`*/;
SET character_set_client = @saved_cs_client;

--
-- Table structure for table `account`
--

DROP TABLE IF EXISTS `account`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `account` (
  `account_uuid` binary(16) NOT NULL,
  `client_uuid` binary(16) NOT NULL,
  `type` varchar(20) NOT NULL,
  `status` varchar(20) NOT NULL,
  `opening_date` datetime NOT NULL,
  `initial_deposit` decimal(19,4) NOT NULL,
  `currency_code` char(3) NOT NULL,
  `branch_id` smallint NOT NULL,
  PRIMARY KEY (`account_uuid`),
  KEY `type` (`type`),
  KEY `status` (`status`),
  KEY `currency_code` (`currency_code`),
  KEY `branch_id` (`branch_id`),
  KEY `account_ibfk_1_idx` (`client_uuid`),
  CONSTRAINT `account_ibfk_1` FOREIGN KEY (`client_uuid`) REFERENCES `client` (`client_uuid`),
  CONSTRAINT `account_ibfk_2` FOREIGN KEY (`type`) REFERENCES `account_type` (`type`),
  CONSTRAINT `account_ibfk_3` FOREIGN KEY (`status`) REFERENCES `account_status` (`status`),
  CONSTRAINT `account_ibfk_4` FOREIGN KEY (`currency_code`) REFERENCES `currency` (`code`),
  CONSTRAINT `account_ibfk_5` FOREIGN KEY (`branch_id`) REFERENCES `branch` (`branch_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `account_status`
--

DROP TABLE IF EXISTS `account_status`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `account_status` (
  `status` varchar(20) NOT NULL,
  PRIMARY KEY (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `account_type`
--

DROP TABLE IF EXISTS `account_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `account_type` (
  `type` varchar(20) NOT NULL,
  PRIMARY KEY (`type`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `audit_log`
--

DROP TABLE IF EXISTS `audit_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `audit_log` (
  `log_id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `action_by_user_uuid` binary(16) NOT NULL,
  `action_to_uuid` binary(16) DEFAULT NULL,
  `after_value` text,
  `attribute_name` text,
  `before_value` text,
  `crud_action` text,
  `action_table` text,
  `API_path` text,
  `log_type` text,
  `date_time` timestamp NULL DEFAULT NULL,
  `log_message` text,
  PRIMARY KEY (`log_id`),
  UNIQUE KEY `log_id` (`log_id`),
  KEY `audit_log_ibfk_1_idx` (`action_by_user_uuid`),
  CONSTRAINT `audit_log_ibfk_1` FOREIGN KEY (`action_by_user_uuid`) REFERENCES `user` (`user_uuid`),
  CONSTRAINT `audit_log_chk_1` CHECK ((`crud_action` in (_utf8mb4'Create',_utf8mb4'Read',_utf8mb4'Update',_utf8mb4'Delete'))),
  CONSTRAINT `audit_log_chk_2` CHECK ((`log_type` in (_utf8mb4'SUCCESS',_utf8mb4'WARNING',_utf8mb4'ERROR',_utf8mb4'CALLED',_utf8mb4'EMAIL')))
) ENGINE=InnoDB AUTO_INCREMENT=6819 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `branch`
--

DROP TABLE IF EXISTS `branch`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `branch` (
  `branch_id` smallint NOT NULL,
  `branch` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`branch_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `client`
--

DROP TABLE IF EXISTS `client`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `client` (
  `client_uuid` binary(16) NOT NULL,
  `first_name` varchar(50) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL,
  `last_name` varchar(50) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL,
  `date_of_birth` date NOT NULL,
  `gender` enum('Male','Female','Non-binary','Prefer not to say') NOT NULL,
  `email` varchar(320) NOT NULL,
  `phone` varchar(16) NOT NULL,
  `address` varchar(100) NOT NULL,
  `city` varchar(50) NOT NULL,
  `state` varchar(50) NOT NULL,
  `country` varchar(50) NOT NULL,
  `postal_code` varchar(10) NOT NULL,
  `created_datetime` datetime NOT NULL,
  `created_by_user_uuid` binary(16) NOT NULL,
  `managed_by_user_uuid` binary(16) NOT NULL,
  `deleted` tinyint(1) NOT NULL,
  `verified` tinyint(1) NOT NULL,
  PRIMARY KEY (`client_uuid`),
  UNIQUE KEY `email` (`email`),
  UNIQUE KEY `phone` (`phone`),
  KEY `created_by_user_uuid` (`created_by_user_uuid`),
  KEY `managed_by_user_uuid` (`managed_by_user_uuid`),
  CONSTRAINT `client_ibfk_1` FOREIGN KEY (`created_by_user_uuid`) REFERENCES `user` (`user_uuid`),
  CONSTRAINT `client_ibfk_2` FOREIGN KEY (`managed_by_user_uuid`) REFERENCES `user` (`user_uuid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `currency`
--

DROP TABLE IF EXISTS `currency`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `currency` (
  `name` varchar(25) NOT NULL,
  `code` char(3) NOT NULL,
  `symbol` varchar(5) NOT NULL,
  PRIMARY KEY (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `root_admin`
--

DROP TABLE IF EXISTS `root_admin`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `root_admin` (
  `user_uuid` binary(16) NOT NULL,
  `session_token` char(64) DEFAULT NULL,
  `password` char(64) NOT NULL,
  `salt` char(16) NOT NULL,
  PRIMARY KEY (`user_uuid`),
  CONSTRAINT `root_admin_ibfk_1` FOREIGN KEY (`user_uuid`) REFERENCES `user` (`user_uuid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `user_uuid` binary(16) NOT NULL,
  `first_name` varchar(30) NOT NULL,
  `last_name` varchar(30) NOT NULL,
  `email` varchar(50) NOT NULL,
  `created_datetime` datetime NOT NULL,
  `created_by_uuid` binary(16) NOT NULL,
  `user_role` enum('root','admin','agent') NOT NULL,
  `deleted` tinyint(1) NOT NULL,
  PRIMARY KEY (`user_uuid`),
  UNIQUE KEY `email` (`email`),
  KEY `created_by_uuid` (`created_by_uuid`),
  CONSTRAINT `user_ibfk_1` FOREIGN KEY (`created_by_uuid`) REFERENCES `user` (`user_uuid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Final view structure for view `AccountView`
--

/*!50001 DROP VIEW IF EXISTS `AccountView`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`admin`@`%` SQL SECURITY DEFINER */
/*!50001 VIEW `AccountView` AS select `a`.`account_uuid` AS `account_uuid`,`a`.`client_uuid` AS `client_uuid`,`a`.`type` AS `type`,`a`.`status` AS `status`,`a`.`opening_date` AS `opening_date`,`a`.`initial_deposit` AS `initial_deposit`,`a`.`currency_code` AS `currency_code`,`a`.`branch_id` AS `branch_id`,`c`.`email` AS `email`,concat(`c`.`first_name`,' ',`c`.`last_name`) AS `client_full_name`,`c`.`managed_by_user_uuid` AS `managed_by_user_uuid`,concat(`u`.`first_name`,' ',`u`.`last_name`) AS `agent_full_name`,`b`.`branch` AS `branch` from (((`account` `a` join `client` `c` on((`a`.`client_uuid` = `c`.`client_uuid`))) join `user` `u` on((`u`.`user_uuid` = `c`.`managed_by_user_uuid`))) join `branch` `b` on((`b`.`branch_id` = `a`.`branch_id`))) */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `Audit_LogView`
--

/*!50001 DROP VIEW IF EXISTS `Audit_LogView`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`admin`@`%` SQL SECURITY DEFINER */
/*!50001 VIEW `Audit_LogView` AS select `al`.`log_id` AS `log_id`,`al`.`action_by_user_uuid` AS `action_by_user_uuid`,`al`.`action_to_uuid` AS `action_to_uuid`,`al`.`after_value` AS `after_value`,`al`.`attribute_name` AS `attribute_name`,`al`.`before_value` AS `before_value`,`al`.`crud_action` AS `crud_action`,`al`.`action_table` AS `action_table`,`al`.`API_path` AS `API_path`,`al`.`log_type` AS `log_type`,`al`.`date_time` AS `date_time`,`al`.`log_message` AS `log_message`,concat(`u`.`first_name`,' ',`u`.`last_name`) AS `action_by_full_name`,`u`.`user_role` AS `action_by_user_role`,coalesce(`c`.`managed_by_user_uuid`,`c2`.`managed_by_user_uuid`) AS `managed_by_user_uuid`,coalesce(concat(`um`.`first_name`,' ',`um`.`last_name`),concat(`um2`.`first_name`,' ',`um2`.`last_name`)) AS `managed_by_full_name` from ((((((`audit_log` `al` left join `user` `u` on((`al`.`action_by_user_uuid` = `u`.`user_uuid`))) left join `client` `c` on(((`al`.`action_table` = 'Client') and (`al`.`action_to_uuid` = `c`.`client_uuid`)))) left join `user` `um` on((`c`.`managed_by_user_uuid` = `um`.`user_uuid`))) left join `account` `ac` on(((`al`.`action_table` = 'Account') and (`al`.`action_to_uuid` = `ac`.`account_uuid`)))) left join `client` `c2` on((`ac`.`client_uuid` = `c2`.`client_uuid`))) left join `user` `um2` on((`c2`.`managed_by_user_uuid` = `um2`.`user_uuid`))) */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `ClientView`
--

/*!50001 DROP VIEW IF EXISTS `ClientView`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`admin`@`%` SQL SECURITY DEFINER */
/*!50001 VIEW `ClientView` AS select `c`.`client_uuid` AS `client_uuid`,`c`.`first_name` AS `first_name`,`c`.`last_name` AS `last_name`,`c`.`date_of_birth` AS `date_of_birth`,`c`.`gender` AS `gender`,`c`.`email` AS `email`,`c`.`phone` AS `phone`,`c`.`address` AS `address`,`c`.`city` AS `city`,`c`.`state` AS `state`,`c`.`country` AS `country`,`c`.`postal_code` AS `postal_code`,`c`.`created_datetime` AS `created_datetime`,`c`.`created_by_user_uuid` AS `created_by_user_uuid`,`c`.`managed_by_user_uuid` AS `managed_by_user_uuid`,`c`.`deleted` AS `deleted`,`c`.`verified` AS `verified`,concat(`c`.`first_name`,' ',`c`.`last_name`) AS `client_full_name`,concat(`u1`.`first_name`,' ',`u1`.`last_name`) AS `created_full_name`,concat(`u2`.`first_name`,' ',`u2`.`last_name`) AS `managed_full_name` from ((`client` `c` join `user` `u1` on((`c`.`created_by_user_uuid` = `u1`.`user_uuid`))) join `user` `u2` on((`c`.`managed_by_user_uuid` = `u2`.`user_uuid`))) */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `Root_AdminView`
--

/*!50001 DROP VIEW IF EXISTS `Root_AdminView`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`admin`@`%` SQL SECURITY DEFINER */
/*!50001 VIEW `Root_AdminView` AS select `ra`.`user_uuid` AS `user_uuid`,`ra`.`session_token` AS `session_token`,`ra`.`password` AS `password`,`ra`.`salt` AS `salt`,concat(`u`.`first_name`,' ',`u`.`last_name`) AS `full_name` from (`root_admin` `ra` join `user` `u` on((`ra`.`user_uuid` = `u`.`user_uuid`))) */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `UserView`
--

/*!50001 DROP VIEW IF EXISTS `UserView`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`admin`@`%` SQL SECURITY DEFINER */
/*!50001 VIEW `UserView` AS select `u1`.`user_uuid` AS `user_uuid`,`u1`.`first_name` AS `first_name`,`u1`.`last_name` AS `last_name`,`u1`.`email` AS `email`,`u1`.`created_datetime` AS `created_datetime`,`u1`.`created_by_uuid` AS `created_by_uuid`,`u1`.`user_role` AS `user_role`,`u1`.`deleted` AS `deleted`,concat(`u2`.`first_name`,' ',`u2`.`last_name`) AS `created_full_name`,concat(`u1`.`first_name`,' ',`u1`.`last_name`) AS `user_full_name` from (`user` `u1` join `user` `u2` on((`u1`.`created_by_uuid` = `u2`.`user_uuid`))) */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;
SET @@SESSION.SQL_LOG_BIN = @MYSQLDUMP_TEMP_LOG_BIN;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-04-13 20:56:30
