from sqladmin import  ModelView
from mysite.database.models import (UserProfile,City,District,Property,PropertyImage,PropertyDocument
,Review,RefreshToken)

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = ['user_name', 'last_name']

class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = ['id', 'user_id', 'token']

class CityAdmin(ModelView, model=City):
    column_list = ['city_name']

class DistrictAdmin(ModelView,model=District):
    column_list = ['id','name','district']

class PropertyAdmin(ModelView,model=Property):
    column_list = ['id','title','property_type','description']

class PropertyImageAdmin(ModelView,model=PropertyImage):
    column_list = ['id','image']

class PropertyDocumentAdmin(ModelView,model=PropertyDocument):
    column_list = ['id','document','name']

class ReviewAdmin(ModelView,model=Review):
    column_list = ['id','comment','rating']