# src/config/config.py

# JWT_SECRET = "123456789"
# JWT_ALGORITHM = "HS256"  # algoritmo de criptografia do token
# JWT_EXP_DELTA_SECONDS = 3600  # validade do token (1 hora)




JWT_SECRET = "123456789"
JWT_ALGORITHM = "HS256"
JWT_EXP_DELTA_SECONDS = 3600          # token de acesso: 1 hora
JWT_REFRESH_EXP_DELTA_SECONDS = 86400  # refresh token: 24 horas