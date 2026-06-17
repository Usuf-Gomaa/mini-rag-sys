from .BaseDataModel import BaseDataModel
from .db_schemas import project 
from .enums.DataBaseEnum import DataBaseEnum          

class ProjectModel(BaseDataModel):

    def __init__(self, db_client: object):
        super().__init__(db_client=db_client)
        self.collection = self.db_client[DataBaseEnum.COLLECTION_PROJECT_NAME.value]

    @classmethod
    async def create_instance(cls,db_client:object):
        instance = cls(db_client)
        await instance.init_collection()
        return instance

    async def init_collection(self):
        all_collections = await self.db_client.list_collection_names()
        if DataBaseEnum.COLLECTION_PROJECT_NAME.value not in all_collections:
            self.collection = self.db_client[DataBaseEnum.COLLECTION_PROJECT_NAME.value]
            indexes = project.get_indexes()
            for index in indexes:
                await self.collection.create_index(
                    index["key"],
                    name=index["name"],
                    unique=index["unique"]
                )
 
    #  التعديل: غيرنا اسم الـ parameter لـ project_obj عشان نلغي الـ TypeError تماماً
    async def create_projects(self, project_obj: project):
        result = await self.collection.insert_one(project_obj.dict(by_alias=True, exclude_unset=True))
        project_obj._id = result.inserted_id

        return project_obj
 

    async def get_project_or_create_one(self, project_id: str):
        record = await self.collection.find_one({
            "project_id": project_id
        })

        if record is None:
            # create new project
            new_project = project(project_id=project_id)
            # التعديل: مررنا الـ new_project الحقيقي اللي اتكريت للدالة فوق
            created_project = await self.create_projects(project_obj=new_project)

            return created_project 
        
        return project(**record)
    

    async def get_all_projects(self, page: int = 1, page_size: int = 10):
        # count total number of documents
        total_documents = await self.collection.count_documents({})

        # التعديل: حساب إجمالي الصفحات بشكل صحيح برمجياً ومنع الـ NameError
        total_pages = total_documents // page_size
        if total_documents % page_size > 0:
            total_pages += 1
        
        # لو الداتابيز فاضية خالص، على الأقل يكون عدد الصفحات 1 بدل 0
        if total_pages == 0:
            total_pages = 1

        cursor = self.collection.find().skip((page - 1) * page_size).limit(page_size)
        projects = []
        async for document in cursor:
            projects.append(
                project(**document)
            )

        return projects, total_pages