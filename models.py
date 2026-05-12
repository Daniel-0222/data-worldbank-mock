from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Country(db.Model):
    __tablename__ = 'countries'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), nullable=False, unique=True, index=True)
    iso_code = db.Column(db.String(3), nullable=False, unique=True)
    iso2_code = db.Column(db.String(2), nullable=True)
    region = db.Column(db.String(100), nullable=False)
    income_level = db.Column(db.String(100), nullable=False)
    capital = db.Column(db.String(200), nullable=True)
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    data = db.relationship('IndicatorData', backref='country', lazy='dynamic')

    def __repr__(self):
        return f'<Country {self.name}>'


class Topic(db.Model):
    __tablename__ = 'topics'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), nullable=False, unique=True, index=True)
    description = db.Column(db.Text, nullable=True)
    indicators = db.relationship('Indicator', backref='topic_rel', lazy='dynamic')

    def __repr__(self):
        return f'<Topic {self.name}>'


class Indicator(db.Model):
    __tablename__ = 'indicators'
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(50), nullable=False, unique=True, index=True)
    name = db.Column(db.String(300), nullable=False)
    description = db.Column(db.Text, nullable=True)
    source = db.Column(db.String(300), nullable=True)
    topic_id = db.Column(db.Integer, db.ForeignKey('topics.id'), nullable=True)
    unit = db.Column(db.String(100), nullable=True)
    data = db.relationship('IndicatorData', backref='indicator', lazy='dynamic')

    def __repr__(self):
        return f'<Indicator {self.code}>'


class IndicatorData(db.Model):
    __tablename__ = 'indicator_data'
    id = db.Column(db.Integer, primary_key=True)
    country_id = db.Column(db.Integer, db.ForeignKey('countries.id'), nullable=False, index=True)
    indicator_id = db.Column(db.Integer, db.ForeignKey('indicators.id'), nullable=False, index=True)
    year = db.Column(db.Integer, nullable=False, index=True)
    value = db.Column(db.Float, nullable=True)

    __table_args__ = (
        db.UniqueConstraint('country_id', 'indicator_id', 'year', name='uix_country_indicator_year'),
        db.Index('ix_country_indicator', 'country_id', 'indicator_id'),
    )

    def __repr__(self):
        return f'<IndicatorData {self.country_id}/{self.indicator_id}/{self.year}={self.value}>'
