import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s: %(message)s"
)

logger = logging.getLogger(__name__)

def get_discount_rate(tier: str, quantity: int) -> float:
    """Trả về tỷ lệ chiết khấu dựa trên hạng thành viên và số lượng"""

    logger.debug(f"Tính chiết khấu | tier={tier}, quantity={quantity}")

    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    if tier == "silver":
        rate = 0.05
    elif tier == "gold":
        rate = 0.10
    elif tier == "diamond":
        rate = 0.15
    else:
        logger.warning(f"Tier không hợp lệ: {tier}")
        rate = 0.0

    if quantity >= 50:
        rate += 0.05  

    logger.debug(f"Discount rate cuối cùng: {rate}")

    return rate

def calculate_agency_total(price: float, quantity: int, tier: str) -> float:
    """Tính tổng tiền sau chiết khấu"""

    if price < 0:
        raise ValueError("Price must not be negative")

    rate = get_discount_rate(tier, quantity)

    final_price = price * (1 - rate) * quantity

    logger.info(f"Tổng tiền sau chiết khấu = {final_price}")

    return final_price

if __name__ == "__main__":
    try:
        calculate_agency_total(100, 50, "gold")
        calculate_agency_total(100, -5, "silver")
    except ValueError as e:
        logger.error(f"Lỗi dữ liệu: {e}")