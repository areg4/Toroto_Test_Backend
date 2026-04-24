import unittest
from unittest.mock import AsyncMock
from app.api.interventions.application.use_case import (
    GetAllInterventionsUseCase, 
    GetNearestNeighborUseCase,
    GetWithinRadiusUseCase,
    GetWithinPolygonUseCase,
    CreateInterventionUseCase
)
from app.api.interventions.entity import Intervention, Coordinates, Metadata, Metrics

class TestGetAllInterventionsUseCase(unittest.IsolatedAsyncioTestCase):
    """Test for GetAllInterventionsUseCase"""

    async def test_execute_returns_interventions_from_repository(self):
        """Test that execute returns all interventions from the repository"""

        mock_repository = AsyncMock()
        mock_db = AsyncMock()

        expected_interventions = [
            Intervention(
                external_id="int_001",
                type="intervention",
                subtype="gavion",
                status="in_progress",
                project_id="proj_02",
                region="north",
                coordinates=Coordinates(lat=20.726894, lon=-103.556495),
                date="2026-02-05",
                timestamp="2026-02-05T07:00:00Z",
                operator_id="fernando",
                priority="high",
                source="csv_upload",
                quality_score=0.0,
                metadata=Metadata(photos_count=0, notes_count=1, offline_captured=True),
                metrics=Metrics(area_m2=2149, length_m=626, estimated_benefit_score=0.42)
            ),
            Intervention(
                external_id="int_002",
                type="intervention",
                subtype="gavion",
                status="in_progress",
                project_id="proj_02",
                region="north",
                coordinates=Coordinates(lat=20.726894, lon=-103.556495),
                date="2026-02-05",
                timestamp="2026-02-05T07:00:00Z",
                operator_id="fernando",
                priority="high",
                source="csv_upload",
                quality_score=0.0,
                metadata=Metadata(photos_count=0, notes_count=1, offline_captured=True),
                metrics=Metrics(area_m2=2149, length_m=626, estimated_benefit_score=0.42)
            )
        ]

        mock_repository.get_interventions = AsyncMock(return_value=expected_interventions)
        use_case = GetAllInterventionsUseCase(mock_repository)

        result = await use_case.execute(mock_db)

        # Assert
        self.assertEqual(result, expected_interventions)
        mock_repository.get_interventions.assert_called_once_with(mock_db)

class TestGetNearestNeighborUseCase(unittest.IsolatedAsyncioTestCase):
    """Test for GetNearestNeighborUseCase"""

    async def test_execute_returns_intervention_nearest_neighbor_from_repository(self):
        """Test the execute returns intervention nearest neighbor from repository"""

        mock_repository = AsyncMock()
        mock_db = AsyncMock()

        expected_interventions = Intervention(
            external_id="int_001",
            type="intervention",
            subtype="gavion",
            status="in_progress",
            project_id="proj_02",
            region="north",
            coordinates=Coordinates(lat=20.726894, lon=-103.556495),
            date="2026-02-05",
            timestamp="2026-02-05T07:00:00Z",
            operator_id="fernando",
            priority="high",
            source="csv_upload",
            quality_score=0.0,
            metadata=Metadata(photos_count=0, notes_count=1, offline_captured=True),
            metrics=Metrics(area_m2=2149, length_m=626, estimated_benefit_score=0.42)
        )

        mock_repository.get_nearest_neighbor = AsyncMock(return_value=expected_interventions)

        use_case = GetNearestNeighborUseCase(mock_repository)

        result = await use_case.execute(lat=20.726894, lon=-103.556495, db=mock_db)

        # Assert
        self.assertEqual(result, expected_interventions)
        mock_repository.get_nearest_neighbor.assert_called_once_with(20.726894, -103.556495, mock_db)

class TestGetWithinRadiusUseCase(unittest.IsolatedAsyncioTestCase):
    """Test for GetWithinRadiusUseCase"""

    async def test_execute_returns_interventions_within_radius_from_repository(self):
        """Test that execute returns all interventions within radius"""

        mock_repository = AsyncMock()
        mock_db = AsyncMock()

        expected_interventions = [
            Intervention(
                external_id="int_001",
                type="intervention",
                subtype="gavion",
                status="in_progress",
                project_id="proj_02",
                region="north",
                coordinates=Coordinates(lat=20.726894, lon=-103.556495),
                date="2026-02-05",
                timestamp="2026-02-05T07:00:00Z",
                operator_id="fernando",
                priority="high",
                source="csv_upload",
                quality_score=0.0,
                metadata=Metadata(photos_count=0, notes_count=1, offline_captured=True),
                metrics=Metrics(area_m2=2149, length_m=626, estimated_benefit_score=0.42)
            ),
            Intervention(
                external_id="int_002",
                type="intervention",
                subtype="gavion",
                status="in_progress",
                project_id="proj_02",
                region="north",
                coordinates=Coordinates(lat=20.726894, lon=-103.556495),
                date="2026-02-05",
                timestamp="2026-02-05T07:00:00Z",
                operator_id="fernando",
                priority="high",
                source="csv_upload",
                quality_score=0.0,
                metadata=Metadata(photos_count=0, notes_count=1, offline_captured=True),
                metrics=Metrics(area_m2=2149, length_m=626, estimated_benefit_score=0.42)
            )
        ]
        expected_radius_to_mts = 5000

        mock_repository.get_within_radius = AsyncMock(return_value=expected_interventions)

        use_case = GetWithinRadiusUseCase(mock_repository)

        radius_to_mts = use_case.convert_radius_to_meters(5)

        result = await use_case.execute(lat=20.726894, lon=-103.556495, radius=5, db=mock_db)

        # Assert
        self.assertEqual(result, expected_interventions)
        # radius convert from Km to m 5 -> 5000
        self.assertEqual(radius_to_mts, expected_radius_to_mts)
        mock_repository.get_within_radius.assert_called_once_with(20.726894, -103.556495, radius_to_mts, mock_db)

class TestGetWithinPolygonUseCase(unittest.IsolatedAsyncioTestCase):
    """Test for GetWithinPolygonUseCase"""

    async def test_execute_returns_interventions_within_polygon_from_repository(self):
        """Test thet execute returns all interventions within polygon from the repository"""
        mock_repository = AsyncMock()
        mock_db = AsyncMock()

        expected_interventions = [
            Intervention(
                external_id="int_001",
                type="intervention",
                subtype="gavion",
                status="in_progress",
                project_id="proj_02",
                region="north",
                coordinates=Coordinates(lat=20.726894, lon=-103.556495),
                date="2026-02-05",
                timestamp="2026-02-05T07:00:00Z",
                operator_id="fernando",
                priority="high",
                source="csv_upload",
                quality_score=0.0,
                metadata=Metadata(photos_count=0, notes_count=1, offline_captured=True),
                metrics=Metrics(area_m2=2149, length_m=626, estimated_benefit_score=0.42)
            ),
            Intervention(
                external_id="int_002",
                type="intervention",
                subtype="gavion",
                status="in_progress",
                project_id="proj_02",
                region="north",
                coordinates=Coordinates(lat=20.726894, lon=-103.556495),
                date="2026-02-05",
                timestamp="2026-02-05T07:00:00Z",
                operator_id="fernando",
                priority="high",
                source="csv_upload",
                quality_score=0.0,
                metadata=Metadata(photos_count=0, notes_count=1, offline_captured=True),
                metrics=Metrics(area_m2=2149, length_m=626, estimated_benefit_score=0.42)
            )
        ]

        expected_polygon_wkt = 'POLYGON ((-103.46 20.79, -103.27 20.79, -103.27 20.93, -103.46 20.93, -103.46 20.79))'

        coordinates = [[-103.46,20.79],[-103.27,20.79],[-103.27,20.93],[-103.46,20.93], [-103.46,20.79]]

        mock_repository.get_within_polygon = AsyncMock(return_value=expected_interventions)

        use_case = GetWithinPolygonUseCase(mock_repository)

        polygon_wkt = use_case.convert_polygon_to_wkt(coordinates)
        result = await use_case.execute(polygon=coordinates, db=mock_db)

        # Assert
        # coordinates to polygon wkt
        self.assertEqual(polygon_wkt, expected_polygon_wkt)
        self.assertEqual(result, expected_interventions)
        mock_repository.get_within_polygon.assert_called_once_with(polygon_wkt, mock_db)

class TestCreateInterventionUseCase(unittest.IsolatedAsyncioTestCase):
    """Test for CreateInterventionUseCase"""

    async def test_execute_returns_created_intervention(self):
        """Test that execute returns the created intervention from repository"""

        mock_repository = AsyncMock()
        mock_db= AsyncMock()

        created_intervention = Intervention(
            external_id="int_001",
            type="intervention",
            subtype="gavion",
            status="in_progress",
            project_id="proj_02",
            region="north",
            coordinates=Coordinates(lat=20.726894, lon=-103.556495),
            date="2026-02-05",
            timestamp="2026-02-05T07:00:00Z",
            operator_id="fernando",
            priority="high",
            source="csv_upload",
            quality_score=0.0,
            metadata=Metadata(photos_count=0, notes_count=1, offline_captured=True),
            metrics=Metrics(area_m2=2149, length_m=626, estimated_benefit_score=0.42)
        )

        mock_repository.create_intervention = AsyncMock(return_value=created_intervention)

        use_case = CreateInterventionUseCase(mock_repository)

        result = await use_case.execute(created_intervention, mock_db)

        # Assert
        self.assertEqual(result.external_id, "int_001")
        self.assertEqual(result, created_intervention)
        mock_repository.create_intervention.assert_called_once()