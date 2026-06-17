from .BaseDataModel import BaseDataModel
from .db_schemas import Asset,project
from .enums.DataBaseEnum import DataBaseEnum          
from bson import ObjectId

class AssetModel(BaseDataModel):
    
    
    def __init__(self, db_client: object):
        super().__init__(db_client=db_client)
        self.collection = self.db_client[DataBaseEnum.COLLECTION_ASSET_NAME.value]

    @classmethod
    async def create_instance(cls,db_client:object):
        instance = cls(db_client)
        await instance.init_collection()
        return instance

    async def init_collection(self):
        all_collections = await self.db_client.list_collection_names()
        if DataBaseEnum.COLLECTION_ASSET_NAME.value not in all_collections:
            self.collection = self.db_client[DataBaseEnum.COLLECTION_ASSET_NAME.value]
            indexes = Asset.get_indexes()
            
            # بنجيب الـ indexes اللي موجودة حالياً في الكوليكشن عشان نمنع التضارب
            existing_indexes = []
            try:
                cursor = self.collection.list_indexes()
                existing_indexes = [idx["name"] for idx in await cursor.to_list(length=None)]
            except Exception:
                pass

            for index in indexes:
                # 🟢 الحل الحاسم: لو لقانا index قديم بنفس الاسم، بنشيله الأول عشان ننزل الجديد الفابريكا
                if index["name"] in existing_indexes:
                    try:
                        await self.collection.drop_index(index["name"])
                    except Exception:
                        pass
                
                # الـ Structure بتاعك زي ما هو تماماً أهو:
                await self.collection.create_index(
                    index["key"],
                    name=index["name"],
                    unique=index["unique"]
                )
    

    async def create_asset(self,asset:Asset):

        result = await self.collection.insert_one(asset.dict(by_alias=True, exclude_unset=True))
        asset.id = result.inserted_id

        return asset
    

    async def get_all_project_assets(self, asset_project_id: str):

        return await self.collection.find({
            "asset_project_id": ObjectId(asset_project_id) if isinstance(asset_project_id, str) else asset_project_id
        }).to_list(length=None)