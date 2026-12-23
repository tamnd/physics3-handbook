---
title: Những quan niệm sai
source: content/T1-thermal-physics/07-the-second-law/06-sdl-misconceptions.md
source_hash: "543e65f0"
translator: agent
reviewed_by: ""
---

Nguyên lí thứ hai được trích dẫn nhiều hơn mọi định luật vật lí khác, và thường bị trích sai. Những chữ như "mất đi", "mất trật tự" và "không bao giờ" kéo nó ra xa hơn tầm của nó. Dưới đây là sáu chỗ hay nhầm, kèm bằng chứng bác bỏ từng chỗ.

::: misconception mis:sdl-energy-lost (Nguyên lí thứ hai nói rằng năng lượng bị mất đi)
Nguyên lí thứ nhất vẫn đúng trong mọi quá trình, và không có năng lượng nào mất đi. Điều nguyên lí thứ hai giới hạn là phần có thể thành công. Cốc \qty{0.25}{kg} nước ở \qty{90}{°C} trong căn phòng ở \qty{20}{°C} nhả cho căn phòng \qty{73.3}{kJ} khi nguội. Cho chạy qua các động cơ thuận nghịch, nhiều nhất \qty{7.56}{kJ} trong số đó có thể thành công (@ex:sdl-max-work trong @sec:sdl-carnot-theorem). Khi cốc đã nguội, năng lượng vẫn còn nguyên trong không khí của căn phòng, nhưng không động cơ nào lấy được chút công nào từ nó.
:::

::: misconception mis:sdl-fridge (Tủ lạnh vi phạm nguyên lí thứ hai)
Tủ lạnh chuyển nhiệt từ bên trong lạnh ra căn bếp ấm hơn, nhưng đó không phải kết quả duy nhất của nó. Nó còn nhận công từ lưới điện, và căn bếp nhận cả nhiệt lượng lẫn công ấy. Phát biểu Clausius chỉ cấm tủ lạnh không cần công (@sec:sdl-statements). Trong @lab:sdl-peltier, mô-đun chuyển \qty{6972}{J} ra khỏi cốc với \qty{6000}{J} công, và bát nhận khoảng \qty{13}{kJ}. Nguyên lí thứ hai đặt giới hạn cho công chứ không cấm hẳn: giữa \qty{270}{K} và \qty{300}{K}, @eq:sdl-fridge-limit cho phép nhiều nhất $270/30 = 9$ jun nhiệt cho mỗi jun công.
:::

::: misconception mis:sdl-slow (Thuận nghịch nghĩa là chậm)
Quá trình thuận nghịch phải chậm, nhưng chậm thôi thì chưa đủ. Nén khí chậm bằng một pit-tông cọ vào thành, ma sát sẽ biến công thành nhiệt mà không lần nén ngược nào trả lại được. Để nhiệt rò chậm qua thành một bình qua độ chênh \qty{60}{K}, sự rò ấy vẫn chỉ đi một chiều (@sec:sdl-irreversible). Quá trình chỉ thuận nghịch khi mọi ma sát tiến tới không và mọi nhiệt lượng đi qua một độ chênh tiến tới không. Khi đó, một thay đổi rất nhỏ của điều kiện sẽ đưa nó quay lại.
:::

::: misconception mis:sdl-engines-only (Nguyên lí thứ hai chỉ áp dụng cho động cơ)
Phát biểu Kelvin và phát biểu Clausius nói về động cơ và tủ lạnh, nhưng nguyên lí này áp dụng cho mọi quá trình. Giãn nở tự do không có động cơ nào trong đó, thế nhưng hãy giả sử khí có thể tự gom về một nửa hộp. Rồi cho nó giãn nở đẩy một pit-tông ở \qty{300}{K}, như @ex:sdl-undo chạy ngược. Khí lấy \qty{173}{J} nhiệt từ căn phòng và sinh công \qty{173}{J}. Chu trình ấy sẽ biến nhiệt thành công mà không có kết quả nào khác, trái với Kelvin. Điều đó cũng đúng với ma sát, với sự trộn nước nóng và nước lạnh và với cốc trà đang nguội (@sec:sdl-irreversible). Nguyên lí này giải thích vì sao mỗi quá trình ấy chỉ đi một chiều.
:::

::: misconception mis:sdl-disorder (Sự mất trật tự luôn tăng ở khắp nơi)
Trật tự có thể tăng ở một chỗ, miễn là môi trường xung quanh trả giá cho nó. Ở phần 2 của @lab:sdl-peltier, nước trong cốc lạnh đi trong khi bát ấm lên, và nhiệt độ hai bên tách xa nhau. Trong ngăn đá, nước thành tinh thể nước đá có trật tự. Ở mỗi trường hợp, công đi vào và nhiệt đi ra môi trường xung quanh. Nguyên lí thứ hai không nói gì về riêng một phần của hệ. Chương 8 nói điều này chính xác bằng entropy, đại lượng có thể giảm ở một vật nếu nó tăng nhiều hơn ở nơi khác.
:::

::: misconception mis:sdl-cold-to-hot (Nhiệt không thể chảy từ lạnh sang nóng)
Nhiệt có thể chảy từ vật lạnh sang vật nóng, nhưng không thể như kết quả duy nhất. Phát biểu Clausius có điều kiện ấy trong đó (@sec:sdl-statements), và điều kiện ấy quyết định tất cả. Tủ lạnh, bơm nhiệt và mô-đun của @lab:sdl-peltier đều chuyển nhiệt ngược một độ chênh nhiệt độ, mỗi thứ đều nhờ công từ bên ngoài. Không có công, nhiệt chảy từ nóng sang lạnh. Tắt nguồn điện trong bài thực hành, bát sẽ lại làm cốc ấm lên.
:::
