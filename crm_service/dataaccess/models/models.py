from typing import List, Optional

from sqlalchemy import BINARY, CHAR, VARBINARY, CheckConstraint, Column, DECIMAL, Date, DateTime, Enum, ForeignKeyConstraint, Index, SmallInteger, String, TIMESTAMP, Table, Text, text
from sqlalchemy.dialects.mysql import BIGINT, TINYINT, VARCHAR
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
import datetime
import decimal
from bizlogic.extensions import db

t_AccountView = Table(
    'AccountView', db.Model.metadata,
    Column('account_uuid', BINARY(16)),
    Column('client_uuid', BINARY(16)),
    Column('type', String(20)),
    Column('status', String(20)),
    Column('opening_date', DateTime),
    Column('initial_deposit', DECIMAL(19, 4)),
    Column('currency_code', CHAR(3)),
    Column('branch_id', SmallInteger),
    Column('client_full_name', String(101)),
    Column('managed_by_user_uuid', BINARY(16)),
    Column('agent_full_name', String(61)),
    Column('branch', String(30)),
    Column('email', String(320))
)


t_Audit_LogView = Table(
    'Audit_LogView', db.Model.metadata,
    Column('log_id', BIGINT, server_default=text("'0'")),
    Column('action_by_user_uuid', BINARY(16)),
    Column('action_to_uuid', BINARY(16)),
    Column('after_value', Text),
    Column('attribute_name', Text),
    Column('before_value', Text),
    Column('crud_action', Text),
    Column('action_table', Text),
    Column('API_path', Text),
    Column('log_type', Text),
    Column('date_time', TIMESTAMP),
    Column('log_message', Text),
    Column('action_by_full_name', String(61)),
    Column('action_by_user_role', Enum('root', 'admin', 'agent')),
    Column('managed_by_user_uuid', VARBINARY(16)),
    Column('managed_by_full_name', String(61))
)


t_ClientView = Table(
    'ClientView', db.Model.metadata,
    Column('client_uuid', BINARY(16)),
    Column('first_name', String(50)),
    Column('last_name', String(50)),
    Column('date_of_birth', Date),
    Column('gender', Enum('Male', 'Female', 'Non-binary', 'Prefer not to say')),
    Column('email', String(320)),
    Column('phone', String(16)),
    Column('address', String(100)),
    Column('city', String(50)),
    Column('state', String(50)),
    Column('country', String(50)),
    Column('postal_code', String(10)),
    Column('created_datetime', DateTime),
    Column('created_by_user_uuid', BINARY(16)),
    Column('managed_by_user_uuid', BINARY(16)),
    Column('deleted', TINYINT(1)),
    Column('verified', TINYINT(1)),
    Column('client_full_name', String(101)),
    Column('created_full_name', String(61)),
    Column('managed_full_name', String(61))
)


t_Root_AdminView = Table(
    'Root_AdminView', db.Model.metadata,
    Column('user_uuid', BINARY(16)),
    Column('session_token', CHAR(64)),
    Column('password', CHAR(64)),
    Column('salt', CHAR(16)),
    Column('full_name', String(61))
)


t_UserView = Table(
    'UserView', db.Model.metadata,
    Column('user_uuid', BINARY(16)),
    Column('first_name', String(30)),
    Column('last_name', String(30)),
    Column('email', String(50)),
    Column('created_datetime', DateTime),
    Column('created_by_uuid', BINARY(16)),
    Column('user_role', Enum('root', 'admin', 'agent')),
    Column('deleted', TINYINT(1)),
    Column('created_full_name', String(61)),
    Column('user_full_name', String(61))
)

class AccountView(db.Model):
    __table__ = t_AccountView
    __mapper_args__ = {
        "primary_key": [t_AccountView.c.account_uuid]
    }

class AuditLogView(db.Model):
    __table__ = t_Audit_LogView
    __mapper_args__ = {
        "primary_key": [t_Audit_LogView.c.log_id]
    }

class ClientView(db.Model):
    __table__ = t_ClientView
    __mapper_args__ = {
        "primary_key": [t_ClientView.c.client_uuid]
    }

class RootAdminView(db.Model):
    __table__ = t_Root_AdminView
    __mapper_args__ = {
        "primary_key": [t_Root_AdminView.c.user_uuid]
    }

class UserView(db.Model):
    __table__ = t_UserView
    __mapper_args__ = {
        "primary_key": [t_UserView.c.user_uuid]
    }

class AccountStatus(db.Model):
    __tablename__ = 'account_status'

    status: Mapped[str] = mapped_column(String(20), primary_key=True)

    account: Mapped[List['Account']] = relationship('Account', back_populates='account_status')


class AccountType(db.Model):
    __tablename__ = 'account_type'

    type: Mapped[str] = mapped_column(String(20), primary_key=True)

    account: Mapped[List['Account']] = relationship('Account', back_populates='account_type')


class AuditLog(db.Model):
    __tablename__ = 'audit_log'
    __table_args__ = (
        CheckConstraint("(`crud_action` in (_utf8mb4'Create',_utf8mb4'Read',_utf8mb4'Update',_utf8mb4'Delete'))", name='audit_log_chk_1'),
        CheckConstraint("(`log_type` in (_utf8mb4'SUCCESS',_utf8mb4'WARNING',_utf8mb4'ERROR'))", name='audit_log_chk_2'),
        Index('log_id', 'log_id', unique=True)
    )

    log_id: Mapped[int] = mapped_column(BIGINT, primary_key=True)
    action_by_user_uuid: Mapped[bytes] = mapped_column(BINARY(16))
    action_to_uuid: Mapped[Optional[bytes]] = mapped_column(BINARY(16))
    after_value: Mapped[Optional[str]] = mapped_column(Text)
    attribute_name: Mapped[Optional[str]] = mapped_column(Text)
    before_value: Mapped[Optional[str]] = mapped_column(Text)
    crud_action: Mapped[Optional[str]] = mapped_column(Text)
    action_table: Mapped[Optional[str]] = mapped_column(Text)
    API_path: Mapped[Optional[str]] = mapped_column(Text)
    log_type: Mapped[Optional[str]] = mapped_column(Text)
    date_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP)
    log_message: Mapped[Optional[str]] = mapped_column(Text)


class Branch(db.Model):
    __tablename__ = 'branch'

    branch_id: Mapped[int] = mapped_column(SmallInteger, primary_key=True)
    branch: Mapped[Optional[str]] = mapped_column(String(30))

    account: Mapped[List['Account']] = relationship('Account', back_populates='branch')


class Currency(db.Model):
    __tablename__ = 'currency'

    name: Mapped[str] = mapped_column(String(25))
    code: Mapped[str] = mapped_column(CHAR(3), primary_key=True)
    symbol: Mapped[str] = mapped_column(String(5))

    account: Mapped[List['Account']] = relationship('Account', back_populates='currency')


class User(db.Model):
    __tablename__ = 'user'
    __table_args__ = (
        ForeignKeyConstraint(['created_by_uuid'], ['user.user_uuid'], name='user_ibfk_1'),
        Index('created_by_uuid', 'created_by_uuid'),
        Index('email', 'email', unique=True)
    )

    user_uuid: Mapped[bytes] = mapped_column(BINARY(16), primary_key=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    email: Mapped[str] = mapped_column(String(50))
    created_datetime: Mapped[datetime.datetime] = mapped_column(DateTime)
    created_by_uuid: Mapped[bytes] = mapped_column(BINARY(16))
    user_role: Mapped[str] = mapped_column(Enum('root', 'admin', 'agent'))
    deleted: Mapped[int] = mapped_column(TINYINT(1))

    user: Mapped['User'] = relationship('User', remote_side=[user_uuid], back_populates='user_reverse')
    user_reverse: Mapped[List['User']] = relationship('User', remote_side=[created_by_uuid], back_populates='user')
    client: Mapped[List['Client']] = relationship('Client', foreign_keys='[Client.created_by_user_uuid]', back_populates='user')
    client_: Mapped[List['Client']] = relationship('Client', foreign_keys='[Client.managed_by_user_uuid]', back_populates='user_')


class Client(db.Model):
    __tablename__ = 'client'
    __table_args__ = (
        ForeignKeyConstraint(['created_by_user_uuid'], ['user.user_uuid'], name='client_ibfk_1'),
        ForeignKeyConstraint(['managed_by_user_uuid'], ['user.user_uuid'], name='client_ibfk_2'),
        Index('created_by_user_uuid', 'created_by_user_uuid'),
        Index('email', 'email', unique=True),
        Index('managed_by_user_uuid', 'managed_by_user_uuid'),
        Index('phone', 'phone', unique=True)
    )

    client_uuid: Mapped[bytes] = mapped_column(BINARY(16), primary_key=True)
    first_name: Mapped[str] = mapped_column(VARCHAR(50))
    last_name: Mapped[str] = mapped_column(VARCHAR(50))
    date_of_birth: Mapped[datetime.date] = mapped_column(Date)
    gender: Mapped[str] = mapped_column(Enum('Male', 'Female', 'Non-binary', 'Prefer not to say'))
    email: Mapped[str] = mapped_column(String(320))
    phone: Mapped[str] = mapped_column(String(16))
    address: Mapped[str] = mapped_column(String(100))
    city: Mapped[str] = mapped_column(String(50))
    state: Mapped[str] = mapped_column(String(50))
    country: Mapped[str] = mapped_column(String(50))
    postal_code: Mapped[str] = mapped_column(String(10))
    created_datetime: Mapped[datetime.datetime] = mapped_column(DateTime)
    created_by_user_uuid: Mapped[bytes] = mapped_column(BINARY(16))
    managed_by_user_uuid: Mapped[bytes] = mapped_column(BINARY(16))
    deleted: Mapped[int] = mapped_column(TINYINT(1))
    verified: Mapped[int] = mapped_column(TINYINT(1))

    user: Mapped['User'] = relationship('User', foreign_keys=[created_by_user_uuid], back_populates='client')
    user_: Mapped['User'] = relationship('User', foreign_keys=[managed_by_user_uuid], back_populates='client_')
    account: Mapped[List['Account']] = relationship('Account', back_populates='client')


class RootAdmin(User):
    __tablename__ = 'root_admin'
    __table_args__ = (
        ForeignKeyConstraint(['user_uuid'], ['user.user_uuid'], name='root_admin_ibfk_1'),
    )

    user_uuid: Mapped[bytes] = mapped_column(BINARY(16), primary_key=True)
    password: Mapped[str] = mapped_column(CHAR(64))
    salt: Mapped[str] = mapped_column(CHAR(16))
    session_token: Mapped[Optional[str]] = mapped_column(CHAR(64))


class Account(db.Model):
    __tablename__ = 'account'
    __table_args__ = (
        ForeignKeyConstraint(['branch_id'], ['branch.branch_id'], name='account_ibfk_5'),
        ForeignKeyConstraint(['client_uuid'], ['client.client_uuid'], name='account_ibfk_1'),
        ForeignKeyConstraint(['currency_code'], ['currency.code'], name='account_ibfk_4'),
        ForeignKeyConstraint(['status'], ['account_status.status'], name='account_ibfk_3'),
        ForeignKeyConstraint(['type'], ['account_type.type'], name='account_ibfk_2'),
        Index('account_ibfk_1_idx', 'client_uuid'),
        Index('branch_id', 'branch_id'),
        Index('currency_code', 'currency_code'),
        Index('status', 'status'),
        Index('type', 'type')
    )

    account_uuid: Mapped[bytes] = mapped_column(BINARY(16), primary_key=True)
    client_uuid: Mapped[bytes] = mapped_column(BINARY(16))
    type: Mapped[str] = mapped_column(String(20))
    status: Mapped[str] = mapped_column(String(20))
    opening_date: Mapped[datetime.datetime] = mapped_column(DateTime)
    initial_deposit: Mapped[decimal.Decimal] = mapped_column(DECIMAL(19, 4))
    currency_code: Mapped[str] = mapped_column(CHAR(3))
    branch_id: Mapped[int] = mapped_column(SmallInteger)

    branch: Mapped['Branch'] = relationship('Branch', back_populates='account')
    client: Mapped['Client'] = relationship('Client', back_populates='account')
    currency: Mapped['Currency'] = relationship('Currency', back_populates='account')
    account_status: Mapped['AccountStatus'] = relationship('AccountStatus', back_populates='account')
    account_type: Mapped['AccountType'] = relationship('AccountType', back_populates='account')
