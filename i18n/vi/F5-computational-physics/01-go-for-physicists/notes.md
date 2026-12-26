---
title: Ghi chú
source: content/F5-computational-physics/01-go-for-physicists/notes.md
source_hash: "92b5fbf1"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Robert Griesemer, Rob Pike và Ken Thompson bắt đầu thiết kế Go ở Google năm 2007, và ngôn ngữ được công bố năm 2009 [@donovan2015]. Phiên bản 1.0 ra đời năm 2012 với lời hứa rằng các chương trình viết cho nó sẽ tiếp tục biên dịch được. Công cụ `gofmt` có từ đầu, để không nhóm nào phải tranh cãi về cách trình bày. Công cụ kiểm thử, với các hàm `Test` và các bảng của nó, theo cùng mục đích là mỗi việc có một cách làm đơn giản.
:::

::: note {for=history}
Hội đồng nghiên cứu vụ mất tàu Mars Climate Orbiter báo cáo vào ngày 10 tháng 11 năm 1999 [@mcomib1999]. Hội đồng gọi nguyên nhân gốc là việc không dùng đơn vị mét trong một tệp phần mềm mặt đất về các lực nhỏ, mà các tài liệu giao diện yêu cầu phải theo đơn vị mét. Các lần đốt để xả động lượng của các bánh đà phản lực diễn ra nhiều gấp 10 đến 14 lần so với các nhà dẫn đường dự tính, nên các sai số nhỏ cộng dồn lại. Hội đồng cũng nêu tên các quy trình lẽ ra phải bắt được lỗi. Phần mềm mặt đất không được kiểm tra đủ kĩ, và những nghi ngờ của các nhà dẫn đường về lời giải của họ chỉ được báo cáo không chính thức và không bao giờ được giải quyết. Phát hiện thứ hai là điều chương này tiếp nhận. Một phép kiểm tra không ai chạy thì coi như không tồn tại.
:::

::: note {for=history}
Linus Torvalds viết git năm 2005, khi nhân Linux mất quyền dùng miễn phí công cụ vốn giữ lịch sử của nó [@chacon2014]. Ông nhắm tới tốc độ, một thiết kế đơn giản và nhiều nhánh phát triển cùng lúc, cho một dự án lớn như nhân Linux. Cách tìm bằng chia đôi thì cũ hơn nhiều: đó là phương pháp chia đôi để tìm nghiệm, mà Chương 3 xây dựng. Git áp dụng nó cho một lịch sử, nơi mỗi lần chạy phép kiểm thử đều tốn kém và số lần chạy mới là điều quan trọng.
:::

## Đi tiếp về đâu

Chương 2 mở `float64` ra và cho thấy 16 chữ số của nó từ đâu đến và khi nào chúng cạn. Chương 6 quay lại vòng lặp Euler của chương này và xây dựng các phương pháp bậc cao hơn, được kiểm thử bằng phép kiểm thử hội tụ của @sec:gop-tests. Chương 7 cho thấy vì sao một phương pháp có thể có sai số nhỏ ở mỗi bước mà vẫn trôi dạt qua một lần chạy dài. Bậc của một phương pháp và sai số của phương pháp Euler được trình bày như toán học trong math3:C1. Định lí Taylor với phần dư, mà @eq:gop-bound và khái niệm bậc dựa vào, nằm trong math3:N1.

Mức sàn mà sai số làm tròn đặt dưới một bước ngắn là chủ đề của Chương 2. Chương 3 tìm nghiệm bằng đúng phép chia đôi mà `git bisect` dùng trên một lịch sử. Chương 12 lấy số ngẫu nhiên từ một bộ sinh có hạt giống, để các lần chạy của nó lặp lại được như @sec:gop-version-control đòi hỏi. Phép đo hiệu năng của @sec:gop-debugging quay lại mỗi khi một phương pháp bậc cao hơn tự nhận là rẻ hơn với cùng một sai số.

## Các sách khác

Donovan và Kernighan [@donovan2015] là cuốn sách chuẩn về Go. Chương 11 của sách nói về kiểm thử, bảng các trường hợp và độ phủ. Newman [@newman2013] dạy vật lí tính toán bằng Python và trình bày phần lớn các phương pháp của tập này với các chương trình mẫu; Chương 8 của sách ấy tính từng bước các phương trình vi phân thường. Press và các đồng tác giả [@press2007] cho các phương pháp kèm mã và nhiều lời khuyên về khi nào chúng thất bại. Chacon và Straub [@chacon2014] dạy git và có thể đọc miễn phí; Chương 7 của sách nói về cách tìm bằng chia đôi.
