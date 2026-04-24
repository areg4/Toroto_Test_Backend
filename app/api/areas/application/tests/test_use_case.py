import unittest
from unittest.mock import AsyncMock
from app.api.areas.application.use_case import GetAllAreasUseCase, CreateAreaUseCase
from app.api.areas.entity import Area, Geometry


class TestGetAllAreasUseCase(unittest.IsolatedAsyncioTestCase):
    """Tests for GetAllAreasUseCase"""

    async def test_execute_returns_areas_from_repository(self):
        """Test that execute returns all areas from the repository"""
        mock_repository = AsyncMock()
        mock_db = AsyncMock()
        
        expected_areas = [
            Area(
                area_id="area_a",
                name="Test Area A",
                geometry=Geometry(type="Polygon", coordinates=[[[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]])
            ),
            Area(
                area_id="area_b",
                name="Test Area B",
                geometry=Geometry(type="Polygon", coordinates=[[[1, 1], [2, 1], [2, 2], [1, 2], [1, 1]]])
            ),
        ]
        mock_repository.get_areas = AsyncMock(return_value=expected_areas)
        
        use_case = GetAllAreasUseCase(mock_repository)
        
        result = await use_case.execute(mock_db)
        
        # Assert
        self.assertEqual(result, expected_areas)
        mock_repository.get_areas.assert_called_once_with(mock_db)

    async def test_execute_returns_empty_list_when_no_areas(self):
        """Test that execute returns empty list when no areas exist"""
        mock_repository = AsyncMock()
        mock_db = AsyncMock()
        
        mock_repository.get_areas = AsyncMock(return_value=[])
        
        use_case = GetAllAreasUseCase(mock_repository)
        
        result = await use_case.execute(mock_db)
        
        # Assert
        self.assertEqual(result, [])
        mock_repository.get_areas.assert_called_once_with(mock_db)


class TestCreateAreaUseCase(unittest.IsolatedAsyncioTestCase):
    """Tests for CreateAreaUseCase"""

    async def test_execute_creates_area_via_repository(self):
        """Test that execute creates an area through the repository"""
        # Arrange
        mock_repository = AsyncMock()
        mock_db = AsyncMock()
        
        area_data = Area(
            area_id="area_t",
            name="Area Test",
            geometry=Geometry(type="Polygon", coordinates=[[[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]])
        )
        
        mock_repository.create_area = AsyncMock(return_value=area_data)
        
        use_case = CreateAreaUseCase(mock_repository)
        
        result = await use_case.execute(area_data, mock_db)
        
        # Assert
        self.assertEqual(result, area_data)
        mock_repository.create_area.assert_called_once_with(area_data, mock_db)

    async def test_execute_returns_created_area(self):
        """Test that execute returns the created area from repository"""
        mock_repository = AsyncMock()
        mock_db = AsyncMock()
        
        created_area = Area(
            area_id="area_t",
            name="Created Area Test",
            geometry=Geometry(type="Polygon", coordinates=[[[2, 2], [3, 2], [3, 3], [2, 3], [2, 2]]])
        )
        
        mock_repository.create_area = AsyncMock(return_value=created_area)
        
        use_case = CreateAreaUseCase(mock_repository)
        
        result = await use_case.execute(created_area, mock_db)
        
        # Assert
        self.assertEqual(result.area_id, "area_t")
        self.assertEqual(result.name, "Created Area Test")
        mock_repository.create_area.assert_called_once()


if __name__ == "__main__":
    unittest.main()