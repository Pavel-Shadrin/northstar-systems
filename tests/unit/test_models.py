
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from packages.core.database import Base
from packages.core.models import (
    Dataset,
    DatasetStatus,
    FileAsset,
    FileStatus,
    JobStatus,
    JobType,
    Objective,
    ProcessingJob,
    Project,
)


def test_create_project_and_dataset(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        project = Project(
            name="Test Project",
            description="Testing the core data models",
        )

        dataset = Dataset(
            name="Sample Dataset",
            status=DatasetStatus.REGISTERED,
        )

        project.datasets.append(dataset)
        session.add(project)
        session.commit()

        saved_project = session.scalar(
            select(Project).where(Project.name == "Test Project")
        )

        assert saved_project is not None
        assert saved_project.datasets[0].name == "Sample Dataset"
        assert saved_project.datasets[0].project_id == saved_project.id

    engine.dispose()


def test_create_all_core_entities(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'entities.db'}")
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        project = Project(name="Complete Test Project")

        dataset = Dataset(name="Test Data")
        project.datasets.append(dataset)

        project.objectives.append(
            Objective(
                name="Generate a report",
                description="Produce a report using the supplied data.",
                evaluation_criteria=["Accuracy", "Source references"],
            )
        )

        project.jobs.append(
            ProcessingJob(
                job_type=JobType.INGESTION,
                status=JobStatus.PENDING,
                configuration={"source": "test"},
            )
        )

        session.add(project)
        session.flush()

        dataset.files.append(
            FileAsset(
                original_filename="sample.csv",
                storage_path="data/uploads/sample.csv",
                mime_type="text/csv",
                file_extension=".csv",
                size_bytes=1024,
                sha256="a" * 64,
                status=FileStatus.UPLOADED,
            )
        )

        session.commit()

        assert len(project.datasets) == 1
        assert len(project.objectives) == 1
        assert len(project.jobs) == 1
        assert len(dataset.files) == 1

        assert project.jobs[0].job_type == JobType.INGESTION
        assert dataset.files[0].sha256 == "a" * 64

    engine.dispose()
