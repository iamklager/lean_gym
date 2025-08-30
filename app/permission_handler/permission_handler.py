from kivy.utils import platform

class PermissionHandler():
    """
    This whole thing feels very dumb.
    """

    def __init__(self) -> None:
        self.platform = platform

    def check_write_storage(self) -> bool:
        if self.platform == "linux":
            return True
        elif self.platform == "android":
            from android.permissions import check_permission, Permission
            return check_permission(Permission.WRITE_EXTERNAL_STORAGE)

    def require_write_storage(self) -> None:
        if self.platform == "linux":
            return
        elif self.platform == "android":
            from android.permissions import request_permission, check_permission, Permission
            if check_permission(Permission.WRITE_EXTERNAL_STORAGE):
                return
            else:
                request_permission(Permission.WRITE_EXTERNAL_STORAGE)

    def check_read_storage(self) -> bool:
        if self.platform == "linux":
            return True
        elif self.platform == "android":
            from android.permissions import check_permission, Permission
            return check_permission(Permission.READ_EXTERNAL_STORAGE)

    def require_read_storage(self) -> None:
        if self.platform == "linux":
            return
        elif self.platform == "android":
            from android.permissions import request_permission, check_permission, Permission
            if check_permission(Permission.READ_EXTERNAL_STORAGE):
                return
            else:
                request_permission(Permission.READ_EXTERNAL_STORAGE)
