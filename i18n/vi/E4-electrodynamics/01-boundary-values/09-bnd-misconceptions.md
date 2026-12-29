---
title: Các quan niệm sai
source: content/E4-electrodynamics/01-boundary-values/09-bnd-misconceptions.md
source_hash: "084388d2"
translator: agent
reviewed_by: ""
---

Có sáu ý nghĩ sai hay gặp về bài toán biên. Mỗi ý dưới đây đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:bnd-largest-conductor (Điện trường ở mặt vật dẫn lớn nhất ở chỗ vật dẫn to nhất)
Điện trường ở mặt một vật dẫn phụ thuộc hình dạng, không phụ thuộc kích thước. Một chỗ lồi bán kính bất kì trên mặt phẳng nối đất có $3E_0$ ở đỉnh (@sec:bnd-spheres), và một lon để trần \qty{10}{mm} có cùng $2E_0$ ở mặt trước như một lon \qty{73}{mm} (@sec:bnd-cylinders). Điện trường lớn nhất ở nơi mặt vật cong nhất, ở một mũi nhọn hay một cạnh: một hình trụ elip dài gấp ba lần bề rộng có $4E_0$ ở hai đầu mút (@eq:bnd-ellipse), và một khối phỏng cầu thuôn dài gấp mười lần bề rộng có điện trường gấp 49 lần. Một vật lớn trải phần điện trường tăng thêm ra một vùng rộng hơn, nên một đầu dò đặt cách một xentimét đọc được nhiều hơn ở gần lon lớn.
:::

::: misconception mis:bnd-thick-shield (Một vật dẫn rỗng chỉ che chắn được bên trong nếu nó dày)
Tính duy nhất cho biết điện trường trong một hốc rỗng của vật dẫn bằng không, dù điện trường bên ngoài thế nào, và phép chứng minh không hề dùng đến bề dày của thành (@sec:bnd-uniqueness). Điện tích triệt tiêu điện trường nằm ở mặt ngoài, trong một lớp mỏng hơn bất kì lá kim loại nào. Một cái lồng bằng giấy nhôm nhà bếp che chắn điện trường tĩnh tốt như một hộp thép. Thứ để điện trường lọt vào là một cái lỗ: trong một khe rộng $w$, điện trường tắt dần theo $e^{-\pi z/w}$ (@eq:bnd-slot), và một lỗ \qty{1}{cm} trên hộp còn giữ 62 % điện trường ở độ sâu \qty{1}{mm}, nhưng chỉ còn một phần nghìn sau một ống dài \qty{14}{mm} (@ex:bnd-vent). Bề dày chỉ quan trọng với các trường biến thiên theo thời gian, mà Chương 6 gặp dưới tên độ sâu thấm.
:::

::: misconception mis:bnd-two-answers (Hai thế khác nhau có thể cùng thoả mãn một bộ điều kiện biên)
Nếu hai thế tuân theo cùng một phương trình trong một miền và thoả mãn cùng các điều kiện trên biên của miền, thì hiệu của chúng tuân theo phương trình Laplace và bằng không trên biên. Khi đó năng lượng của trường ứng với hiệu ấy bằng không, nên trường của nó bằng không ở mọi nơi (@der:bnd-uniqueness). Hai đáp số trông khác nhau, như một điện tích ảnh và một chuỗi Legendre cho quả cầu nối đất, thực ra là cùng một hàm viết theo hai cách (@sec:bnd-images). Khi hai phương pháp cho kết quả khác nhau, một trong hai có chỗ sai. Đó chính là cách lưới của @sec:bnd-relaxation được kiểm tra bằng chuỗi.
:::

::: misconception mis:bnd-neutral-no-force (Một vật dẫn trung hoà không chịu lực nào từ một điện tích)
Điện tích trên một vật dẫn trung hoà có tổng bằng không, nhưng không phân bố đều. Điện tích $q$ hút điện tích trái dấu về phía gần và đẩy điện tích cùng dấu ra phía xa, và phần gần bị hút mạnh hơn phần xa bị đẩy. Với một quả cầu trung hoà, lực tổng hợp ở xa giảm theo $1/d^5$ (@eq:bnd-neutral-force trong @sec:bnd-images), và nó luôn là lực hút. Vì thế một cái lược tích điện hút được những mẩu giấy nhôm vụn.
:::

::: misconception mis:bnd-clever-shape (Muốn bẫy tĩnh một điện tích một cách bền vững, chỉ cần một hình dạng khéo léo)
Không một cách sắp xếp nào của các điện tích tĩnh và vật dẫn, dù hình dạng ra sao, giữ được một điện tích ở cân bằng bền trong chân không. Thế ở đó tuân theo phương trình Laplace, và một nghiệm của phương trình Laplace không có cực tiểu bên trong miền của nó, chỉ có điểm yên ngựa (@sec:bnd-uniqueness). Định lí Earnshaw loại bỏ mọi hình dạng cùng một lúc. Bẫy Paul không thắng định lí này bằng hình dạng: nó quay điểm yên ngựa đủ nhanh để điện tích chịu một lực đẩy trung bình hướng về tâm (@ex:bnd-paul). Thêm một từ trường tĩnh vào điện trường tĩnh cũng được, như trong bẫy Penning, vì lực từ không phải là gradien của một thế.
:::

::: misconception mis:bnd-insulator-nothing (Một vật cách điện đặt trong dòng điện không làm gì điện trường)
Vật cách điện không cho dòng điện đi qua, nhưng dòng điện phải vòng qua nó. Các đường dòng dồn sát nhau khi đi qua hai bên sườn, và điện trường ở đó bằng $2E_0$ với vật tròn, cùng thừa số như ở mặt trước một vật dẫn (@eq:bnd-cyl-insulator). Chỉ một vật có cùng độ dẫn điện với nước mới để điện trường như cũ (@eq:bnd-contrast). Trong bài thực hành, lon quấn băng dính và chai nhựa làm điện trường thay đổi nhiều như lon để trần, nhưng ở hai bên sườn thay vì ở mặt trước (@lab:bnd-can-in-tray).
:::
