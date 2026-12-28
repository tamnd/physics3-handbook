---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/11-green/08-grn-misconceptions.md
source_hash: "e4105002"
translator: agent
reviewed_by: ""
---

Người ta thường gặp hàm Green lần đầu dưới dạng một công thức có hàm delta bên trong, và một công thức dễ sinh ra những thói quen mà vật lí không ủng hộ. Dưới đây là sáu thói quen phổ biến. Mỗi điều đi kèm mục hoặc bài thí nghiệm trả lời nó.

::: misconception mis:grn-no-meaning (Hàm Green là một mẹo toán học, tự nó không mang ý nghĩa gì)
Mọi hàm Green trong chương này đều là thứ đo được. Trên sợi dây, đó là hình dạng dưới một túi, mà bài thí nghiệm chụp ảnh lại (@sec:grn-cord-lab). Với chiếc xe, đó là dao động sau một cú hích, còn với thanh đồng, đó là hơi ấm mà một cú chạm của mỏ hàn để lại (@sec:grn-oscillator, @sec:grn-heat-wave). Hàm delta là một tải ngắn hoặc nhỏ so với mọi thứ khác trong bài toán: một túi, một cú hích hay một tiếng nổ.
:::

::: misconception mis:grn-not-reciprocal (Một tải ở A làm B dịch chuyển khác với một tải ở B làm A dịch chuyển)
Hai hình dạng thì khác nhau: một hình lều có góc ở A, hình kia có góc ở B. Nhưng hai con số thì bằng nhau, vì sợi dây có cùng một kiểu điều kiện ở cả hai đầu và $G(x, x') = G(x', x)$ (@sec:grn-construction). Bài thí nghiệm đo cả hai và được cùng \qty{12.3}{mm} (@sec:grn-cord-lab). Tính thuận nghịch mất đi khi biến là thời gian, nơi cả hai điều kiện đều nằm ở lúc bắt đầu, và trên một sợi dây được kéo đi dọc theo chính nó.
:::

::: misconception mis:grn-before-push (Một hàm Green nhân quả có thể đáp ứng sớm hơn cú đẩy một chút)
Theo chính cách dựng, hàm Green nhân quả @eq:grn-causal bằng không với mọi $t < t'$: hệ đứng yên cho tới khi lực tác dụng. Một lực trơn bắt đầu chậm có thể trông như thể đáp ứng đến trước, nhưng mỗi mẩu nhỏ của lực chỉ khởi động một dao động sau chính nó (@sec:grn-oscillator).
:::

::: misconception mis:grn-image-real (Điện tích ảnh là một điện tích thật nằm sau tấm kim loại)
Sau tấm kim loại nối đất là kim loại, và điện thế ở đó bằng không. Ảnh là một điện tích mà nếu nó có mặt ở đó thì sẽ làm điện thế trên tấm bằng không. Phía trên tấm, trường là trường của cả hai, còn điện tích thật nằm trên bề mặt tấm, phân bố theo @eq:grn-surface-charge (@sec:grn-poisson). Tiếng vọng của một tiếng nổ từ bức tường là cùng ý ấy cho âm thanh (@exr:grn-pop-wall).
:::

::: misconception mis:grn-heat-delay (Nhiệt từ một điểm tới một khoảng cách sau một độ trễ)
Nhân nhiệt @eq:grn-heat sau cú chạm không bằng không ở đâu cả, nên cảm biến bắt đầu ấm lên ngay lập tức. Lúc đầu độ tăng nhỏ đến mức không thấy được, và lúc nóng nhất đến sau $x^2/(2D)$, nhưng đó là một đỉnh, không phải lúc nhiệt tới. Nhiệt không có mặt đầu (@sec:grn-heat-wave). Một độ trễ mà trước đó hoàn toàn không có gì là đặc điểm của sóng, vì hàm Green của sóng bằng không bên ngoài nón ánh sáng.
:::

::: misconception mis:grn-one-for-all (Một hàm Green dùng được cho mọi điều kiện biên)
Một hàm Green thuộc về một phương trình với một bộ điều kiện. Hình lều bằng không ở cả hai cột. Một đầu tự do cho một hình dạng khác (@exr:grn-free-end), một tấm kim loại nối đất cần một ảnh mà không gian tự do không cần (@sec:grn-poisson), và hai cái cột hắt lại cú búng mà một sợi dây vô tận mang đi mất (@exr:grn-flick). Cái dùng lại được là phương pháp: hai nghiệm và một bước nhảy, hoặc một tổng các mode.
:::
