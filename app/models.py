from sqlalchemy import Column, ForeignKey, Integer, PrimaryKeyConstraint, String, Boolean, Float, SmallInteger, TIMESTAMP, Date
from sqlalchemy.sql.expression import text
from .database import Base

class Category(Base):
    __tablename__ = "category"

    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String)
    description = Column(String)
    deleted = Column(Boolean, nullable=False, server_default=text('FALSE'))
    created_by = Column(SmallInteger, nullable=False)
    created_date = Column(TIMESTAMP(timezone=True),
                        nullable=False, server_default=text('now()'))
    updated_by = Column(SmallInteger, nullable=False)
    updated_date = Column(TIMESTAMP(timezone=True),
                        nullable=False, server_default=text('now()'))


class Item(Base):
    __tablename__ = "item"

    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    purchase_date = Column(Date, nullable=False, server_default=text('now()'))
    category_id = Column(SmallInteger, ForeignKey("category.id"))
    recurring_id = Column(SmallInteger)
    tags = Column(String)
    deleted = Column(Boolean, nullable=False, server_default=text('FALSE'))
    created_by = Column(SmallInteger, nullable=False)
    created_date = Column(TIMESTAMP(timezone=True),
                        nullable=False, server_default=text('now()'))
    updated_by = Column(SmallInteger, nullable=False)
    updated_date = Column(TIMESTAMP(timezone=True),
                        nullable=False, server_default=text('now()'))


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, nullable=False)
    username = Column(String, nullable=False)
    password = Column(String, nullable=False)
    deleted = Column(Boolean, nullable=False, server_default=text('FALSE'))
    created_by = Column(SmallInteger, nullable=False)
    created_date = Column(TIMESTAMP(timezone=True),
                        nullable=False, server_default=text('now()'))
    updated_by = Column(SmallInteger, nullable=False)
    updated_date = Column(TIMESTAMP(timezone=True),
                        nullable=False, server_default=text('now()'))


class ItemTag(Base):
    __tablename__ = "itemTag"

    item_id = Column(Integer, ForeignKey("item.id"), nullable=False)
    tag = Column(String, nullable=False)

    __table_args__ = (
        PrimaryKeyConstraint('item_id', 'tag'),
    )


class Budget(Base):
    __tablename__ = "budget"

    id = Column(Integer, primary_key=True, nullable=False)
    type = Column(String)
    amount = Column(Float, nullable=False)
    start_date = Column(Date, nullable=False, server_default=text('now()'))
    end_date = Column(Date, nullable=False, server_default=text('now()'))
    deleted = Column(Boolean, nullable=False, server_default=text('FALSE'))
    created_by = Column(SmallInteger, nullable=False)
    created_date = Column(TIMESTAMP(timezone=True),
                        nullable=False, server_default=text('now()'))
    updated_by = Column(SmallInteger, nullable=False)
    updated_date = Column(TIMESTAMP(timezone=True),
                        nullable=False, server_default=text('now()'))