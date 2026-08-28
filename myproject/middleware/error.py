#例外の継承
class BaseError(Exception):
    pass

#アプリケーションの例外のベース
class AppError(BaseError):
    pass

#インターフェイス系の例外のベース
class InterfaceError(AppError):
    pass